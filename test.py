import sys
from types import SimpleNamespace
from typing import Optional, List


class BalloonFestival:
    def __init__(self, yourBalloonNames: List[str]) -> None:
        self.my_team_balloons = yourBalloonNames
        self.festival_balloons = {}
        self.wind_speeds = {}

    def isWindAcceptable(self, current_altitude: float) -> bool:
        cumulative_wind_speed = 0
        for alt in self.wind_speeds:
            cumulative_wind_speed += self.wind_speeds[alt] / (
                1 + ((alt - current_altitude) / 100) ** 2
            )
        return cumulative_wind_speed < 15

    def determine_stable_balloons(self, timestamp: float) -> object:
        self.stable_balloons = []
        for balloon in self.festival_balloons.values():
            if not balloon.is_descended and (
                self.isWindAcceptable(balloon.altitude)
                and timestamp - balloon.timestamp >= 300
            ):
                self.stable_balloons.append(balloon.balloonName)

    def balloon_ascended(
        self, timestamp: float, balloonName: str, altitude: float
    ) -> bool:
        if not (0 <= altitude < 2**15):
            return False
        if balloonName not in self.festival_balloons:
            self.festival_balloons[balloonName] = SimpleNamespace(
                balloonName=balloonName,
                altitude=altitude,
                timestamp=timestamp,
                is_descended=False,
            )
        else:
            b = self.festival_balloons[balloonName]
            b.altitude = altitude
            b.timestamp = timestamp
            b.is_descended = False
        return True

    def balloon_descended(self, timestamp: float, balloonName: str) -> bool:
        b = self.festival_balloons[balloonName]
        b.altitude = 0
        b.timestamp = timestamp
        if b.is_descended:
            return False
        else:
            b.is_descended = True
            return True

    def set_wind_speed(
        self, timestamp: float, altitude: float, windSpeed: float
    ) -> bool:
        if windSpeed in range(0, 25):
            self.wind_speeds[altitude] = windSpeed
            return True
        else:
            return False

    def inspect_balloons(self, timestamp: float) -> List[str]:
        self.determine_stable_balloons(timestamp)
        myStableBalloons = []
        highestCompetitorAltitude = 0

        # Find highest stable competitor balloon altitude
        for balloonName in self.stable_balloons:
            balloon = self.festival_balloons[balloonName]
            if balloonName not in self.my_team_balloons:
                if balloon.altitude > highestCompetitorAltitude:
                    highestCompetitorAltitude = balloon.altitude

        # Find my team's stable balloons at or above highest competitor
        for balloonName in self.stable_balloons:
            balloon = self.festival_balloons[balloonName]
            if (
                balloonName in self.my_team_balloons
                and balloon.altitude >= highestCompetitorAltitude
            ):
                myStableBalloons.append(balloonName)

        return sorted(myStableBalloons)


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
            assert len(args) == 2 or len(args) == 3
            assert (
                balloon_festival is not None
            ), "Init should be called before any other command"
            timestamp: float = float(args[0])
            balloon_name: str = args[1]
            # args[2] (altitude) is ignored if present, as balloon descends to ground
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
