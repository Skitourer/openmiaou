"""Privacy modes: when the camera and the microphone may work (requirements D5 and D8)."""

from dataclasses import dataclass, replace

from openmiaou.perception import Command


@dataclass(frozen=True)
class PrivacyMode:
    """Sleep and guest modes, kept apart so that waking up never ends the guest mode."""

    asleep: bool = False
    guest: bool = False

    @property
    def camera_and_microphone_on(self) -> bool:
        """Tell whether the camera and the microphone may work."""
        return not (self.asleep or self.guest)

    def after(self, command: Command | None) -> "PrivacyMode":
        """Return the mode that follows a command."""
        match command:
            case None:
                return self
            case Command.SLEEP:
                return replace(self, asleep=True)
            case Command.WAKE:
                return replace(self, asleep=False)
            case Command.GUEST_ON:
                return replace(self, guest=True)
            case Command.GUEST_OFF:
                return replace(self, guest=False)
