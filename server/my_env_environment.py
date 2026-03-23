from uuid import uuid4
import random
from openenv.core.env_server.interfaces import Environment
from openenv.core.env_server.types import State

try:
    from ..models import RunnerAction, RunnerObservation
except ImportError:
    from models import RunnerAction, RunnerObservation

class MyEnvironment(Environment):
    SUPPORTS_CONCURRENT_SESSIONS: bool = True

    def __init__(self):
        self._state = State(episode_id=str(uuid4()), step_count=0)
        self._score = 0
        self._speed = 1.0
        self._distance_to_obstacle = random.uniform(3.0, 7.0)
        self._alive = True

    def reset(self) -> RunnerObservation:
        self._state = State(episode_id=str(uuid4()), step_count=0)
        self._score = 0
        self._speed = 1.0
        self._distance_to_obstacle = random.uniform(3.0, 7.0)
        self._alive = True
        return RunnerObservation(
            distance_to_obstacle=self._distance_to_obstacle,
            player_alive=self._alive,
            score=self._score,
            speed=self._speed,
            done=False,
            reward=0.0,
        )

    def step(self, action: RunnerAction) -> RunnerObservation:
        self._state.step_count += 1
        if not self._alive:
            return RunnerObservation(
                distance_to_obstacle=self._distance_to_obstacle,
                player_alive=False,
                score=self._score,
                speed=self._speed,
                done=True,
                reward=-1.0,
            )
        self._distance_to_obstacle -= self._speed
        reward = 0.1
        if self._distance_to_obstacle <= 0:
            if action.jump:
                self._score += 1
                self._speed += 0.1
                self._distance_to_obstacle = random.uniform(3.0, 7.0)
                reward = 1.0
            else:
                self._alive = False
                return RunnerObservation(
                    distance_to_obstacle=0.0,
                    player_alive=False,
                    score=self._score,
                    speed=self._speed,
                    done=True,
                    reward=-1.0,
                )
        return RunnerObservation(
            distance_to_obstacle=self._distance_to_obstacle,
            player_alive=self._alive,
            score=self._score,
            speed=self._speed,
            done=False,
            reward=reward,
        )

    @property
    def state(self) -> State:
        return self._state
