import sys
from typing import Optional, List


class BalloonFestival:
    def __init__(self, yourBalloonNames: List[str]) -> None:
        # Your code here...
        pass

    def balloon_ascended(
        self, timestamp: float, balloonName: str, altitude: float
    ) -> bool:
        # Your code here...
        return False

    def balloon_descended(self, timestamp: float, balloonName: str) -> bool:
        # Your code here...
        return False

    def set_wind_speed(
        self, timestamp: float, altitude: float, windSpeed: float
    ) -> bool:
        # Your code here...
        return False

    def inspect_balloons(self, timestamp: float) -> List[str]:
        # Your code here...
        return []


def main() -> None:
    balloon_festival: Optional[BalloonFestival] = None

    while True:
        try:
            line: str = input()
        except EOFError:
            sys.exit(0)

        parameters: List[str] = line.split()
        if not parameters:
            continue

        keyword: str = parameters[0]
        args: List[str] = parameters[1:]

        if keyword == "Init":
            assert len(args) >= 1
            assert balloon_festival is None, "Init should only be called once"
            balloon_festival = BalloonFestival(args)

        elif keyword == "BalloonAscended":
            assert len(args) == 3
            assert (
                balloon_festival is not None
            ), "Init should be called before any other command"
            timestamp: float = float(args[0])
            balloon_name: str = args[1]
            altitude: float = float(args[2])
            ascended_result: bool = balloon_festival.balloon_ascended(
                timestamp, balloon_name, altitude
            )
            print(f"BalloonAscended={ascended_result}")

        elif keyword == "BalloonDescended":
            assert len(args) == 2
            assert (
                balloon_festival is not None
            ), "Init should be called before any other command"
            timestamp: float = float(args[0])
            balloon_name: str = args[1]
            descended_result: bool = balloon_festival.balloon_descended(
                timestamp, balloon_name
            )
            print(f"BalloonDescended={descended_result}")

        elif keyword == "SetWindSpeed":
            assert len(args) == 3
            assert (
                balloon_festival is not None
            ), "Init should be called before any other command"
            timestamp: float = float(args[0])
            altitude: float = float(args[1])
            wind_speed: float = float(args[2])
            set_wind_result: bool = balloon_festival.set_wind_speed(
                timestamp, altitude, wind_speed
            )
            print(f"SetWindSpeed={set_wind_result}")

        elif keyword == "InspectBalloons":
            assert len(args) == 1
            assert (
                balloon_festival is not None
            ), "Init should be called before any other command"
            timestamp: float = float(args[0])
            inspect_result: List[str] = balloon_festival.inspect_balloons(timestamp)
            print(f"InspectBalloons={inspect_result}")

        else:
            print(f"Malformed input! {keyword}", file=sys.stderr)
            sys.exit(-1)


if __name__ == "__main__":
    main()
