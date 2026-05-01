from __future__ import annotations

from dataclasses import dataclass
from math import hypot

from direct.gui.OnscreenText import OnscreenText
from direct.showbase.ShowBase import ShowBase
from panda3d.core import CardMaker, Vec3, loadPrcFile

loadPrcFile("config.prc")


@dataclass
class Marker:
    node: object
    value: int = 1


class CircuitCourier(ShowBase):
    def __init__(self) -> None:
        super().__init__()
        self.disableMouse()
        self.camera.setPos(0, -12, 0)
        self.camera.lookAt(0, 0, 0)
        self.keys = {"arrow_left": False, "arrow_right": False, "arrow_up": False, "arrow_down": False}
        self.score = 0
        self.score_to_win = 8
        self.player = self._make_card("player", 0.32, (0.1, 0.65, 1.0, 1.0))
        self.player.setPos(-4.1, 0, -2.1)
        self.gate = self._make_card("gate", 0.62, (0.1, 0.75, 0.35, 0.55))
        self.gate.setPos(4.2, 0, 2.0)
        self.pickups = [
            Marker(self._placed_card(f"pickup-{i}", x, z, 0.2, (1.0, 0.82, 0.08, 1.0)))
            for i, (x, z) in enumerate([(-3, -1.2), (-1.8, 1.0), (-0.5, -0.2), (1.0, 1.6), (2.8, 0.4), (3.7, -1.6), (-3.5, 2.0), (0.9, -2.0)])
        ]
        self.hazards = [
            Marker(self._placed_card(f"hazard-{i}", x, z, 0.28, (0.95, 0.2, 0.16, 1.0)), 1)
            for i, (x, z) in enumerate([(-0.8, 1.7), (1.9, -0.6), (3.2, 1.5)])
        ]
        self.hud = OnscreenText(text="", pos=(-1.25, 0.9), scale=0.065, align=0)
        self._bind_input()
        self._update_hud("Collect energy, avoid hazards, reach the gate.")
        self.taskMgr.add(self.update, "update")

    def _make_card(self, name: str, size: float, color: tuple[float, float, float, float]):
        maker = CardMaker(name)
        maker.setFrame(-size, size, -size, size)
        node = self.render.attachNewNode(maker.generate())
        node.setColor(*color)
        return node

    def _placed_card(self, name: str, x: float, z: float, size: float, color: tuple[float, float, float, float]):
        node = self._make_card(name, size, color)
        node.setPos(x, 0, z)
        return node

    def _bind_input(self) -> None:
        for key in self.keys:
            self.accept(key, self._set_key, [key, True])
            self.accept(f"{key}-up", self._set_key, [key, False])
        self.accept("r", self._restart)

    def _set_key(self, key: str, pressed: bool) -> None:
        self.keys[key] = pressed

    def _restart(self) -> None:
        self.score = 0
        self._update_hud("Score reset.")

    def _update_hud(self, message: str = "") -> None:
        self.hud.setText(f"Energy {self.score}/{self.score_to_win}\n{message}")

    def update(self, task):
        dt = globalClock.getDt()
        movement = Vec3(0, 0, 0)
        if self.keys["arrow_left"]:
            movement.x -= 1
        if self.keys["arrow_right"]:
            movement.x += 1
        if self.keys["arrow_up"]:
            movement.z += 1
        if self.keys["arrow_down"]:
            movement.z -= 1
        if movement.lengthSquared() > 0:
            movement.normalize()
            self.player.setPos(self.player.getPos() + movement * 4.0 * dt)

        for pickup in list(self.pickups):
            if self._distance(self.player, pickup.node) < 0.45:
                pickup.node.removeNode()
                self.pickups.remove(pickup)
                self.score += pickup.value
                self._update_hud()

        for hazard in self.hazards:
            hazard.node.setR(hazard.node.getR() + 100 * dt)
            if self._distance(self.player, hazard.node) < 0.5:
                self.score = max(0, self.score - hazard.value)
                self._update_hud("Hazard hit.")

        if self._distance(self.player, self.gate) < 0.7:
            if self.score >= self.score_to_win:
                self._update_hud("Delivery complete.")
            else:
                self._update_hud(f"Collect {self.score_to_win - self.score} more energy.")
        return task.cont

    @staticmethod
    def _distance(a, b) -> float:
        delta = a.getPos() - b.getPos()
        return hypot(delta.x, delta.z)


if __name__ == "__main__":
    CircuitCourier().run()
