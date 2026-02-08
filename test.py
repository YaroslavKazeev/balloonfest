"""
Question 1

You're managing a team of pilots participating in an international hot air balloon festival. Balloons ascend, descend, and periodically update their altitudes. Judges inspect balloons periodically, rewarding stable balloons flying at or above the highest stable competitor altitude.

Balloon stability rules:
• Balloons are stable by default upon ascending.
• Balloons become immediately unstable if wind speed at their altitude exceeds a fixed threshold of 15 m/s (exclusive).
• An unstable balloon can regain stability if it continuously remains at an altitude with safe wind speeds (below threshold) for at least 300 seconds (inclusive).

Wind speed at a given altitude dissipates upward and downward according to the formula:
WindSpeed(h) = WindSpeedAtAltitude / (1 + ((h - WindAltitude) / 100)^2)

Where:
• h is the balloon's altitude.
• WindSpeedAtAltitude is the defined wind speed from multiple altitudes and cumulatively.

Complete the functions described below in the BalloonFestival class. Keep in mind that:
• If a constraint is violated when performing an operation, the operation must fail.
• If a constraint is said to be "guaranteed", you may assume it is never violated.
• Action functions include a timestamp indicating when such action has taken place. They are guaranteed to be globally ever increasing.
• Timestamps are represented as number of seconds since the Unix Epoch (Jan 1, 1970 UTC), using floating-point values valid to the millisecond precision. They are guaranteed to be positive numbers and fit into 32 bits.

• Altitudes are represented in meters, using floating-point values valid to the millimeter precision.
• Speeds are represented in meters per second, using floating-point values valid to the millimeter per second precision.
• Guaranteed input constraints:
  1 ≤ N ≤ 2^15, where N is the total number of instructions given to the program.

__init__(yourBalloonNames: list[string])
• Initializes with list of unique balloon names that belongs to your team. This represents the constructor of the class in whatever programming language being used.
• Guaranteed input constraints:
  1 ≤ len(yourBalloonNames) ≤ 2^15

BalloonAscended(timestamp: float, balloonName: string, altitude: float) -> bool
• Registers that balloon has ascended to a given altitude at the reported timestamp. Returns true if the operation succeeds, and false otherwise.
• Repeated calls for the balloonName should be treated as an update of altitude at the new reported timestamp.
• Input constraints:
  0 ≤ altitude < 2^15

BalloonDescended(timestamp: float, balloonName: string) -> bool
• Registers that a balloon has descended (to the ground) at the reported timestamp. Returns true if the operation succeeds, and false otherwise.
• After descending, a balloon's stability gets fully reset to its default state.
• If the given balloonName is not currently flying, the operation fails.

SetWindSpeed(timestamp: float, altitude: float, windSpeed: float) -> bool
• Updates wind speed centered at a specific altitude. Returns true if the operation succeeds, and false otherwise.

• Input constraints:
  ○ 0 ≤ altitude < 2^15
  ○ 0 ≤ windSpeed < 25

InspectBalloons(timestamp: float) -> list[string]
• Performs inspection, returning sorted names of stable balloons flying at or above the altitude of the highest stable competitor. If none qualify, returns an empty list.

Input Format For Custom Testing
Input to the program is specified using a simple text format. The format and details of parsing are not relevant to answering the question but custom input can be used to help with development and debugging.

The first line must always be in the format below:
    Init <balloonName1> <balloonName2> ...

Each subsequent input line may contain one of the instructions as in the format below:
    BalloonAscended <timestamp> <balloonName> <altitude>
    BalloonDescended <timestamp> <balloonName>
    SetWindSpeed <timestamp> <altitude> <windSpeed>
    InspectBalloons <timestamp>


Sample Case

Sample input (copy and paste into terminal everything inside single quotes)
'
Init Alpha Bravo
BalloonAscended 100 Gamma 3000
BalloonAscended 101 Delta 3200
BalloonAscended 102 Alpha 3300
BalloonAscended 103 Bravo 3100
SetWindSpeed 105 3000 10
SetWindSpeed 106 3200 18
InspectBalloons 500
BalloonDescended 600 Bravo
BalloonDescended 600 Bravo
BalloonAscended 650 Delta 3500
InspectBalloons 700


'

Expected output
BalloonAscended=True
BalloonAscended=True
BalloonAscended=True
BalloonAscended=True
SetWindSpeed=True
SetWindSpeed=True
InspectBalloons=['Alpha', 'Bravo']
BalloonDescended=True
BalloonAscended=True
InspectBalloons=['Alpha']

Explanation
The Init command registers two balloons, Alpha and Bravo, belonging to your team.

The commands BalloonAscended 100 Gamma 3000 and BalloonAscended 101 Delta 3200 register the altitudes of competitor balloons Gamma and Delta. Gamma is at 3000 meters and Delta at 3200 meters.

The commands BalloonAscended 102 Alpha 3300 and BalloonAscended 103 Bravo 3100 register the altitudes of your team's balloons, Alpha and Bravo. Alpha is at 3300 meters, and Bravo is at 3100 meters.

The SetWindSpeed commands set the wind speeds at different altitudes: 10 m/s at 3000 meters, and 18 m/s at 3200 meters.

The InspectBalloons 500 command triggers an inspection.

- Delta has altitude of 3200 is right at the center of a wind stream with speed 18m/s, therefore that's the minimum speed affecting the balloon and Delta can be deemed as not stable.

- Gamma is at 3000 altitude. The wind speed at this altitude is affected by both set reference speeds, adding up to 13.6 m/s, as shown below. This balloon is therefore stable.

  - w3000(3000) = 10 / (1 + (3000 - 3000) / 100)^2 = 10 / (1 + 0) = 10 m/s
  - w3200(3000) = 18 / (1 + (3000 - 3200) / 100)^2 = 18 / (1 + 4)^2 = 18 / (1 + 16) = 18 / 17 = 3.5 m/s

- The wind speed at Alpha's altitude is 10 m/s, so Alpha is stable.

  - w3000(3300) = 10 / (1 + (3300 - 3000) / 100)^2 = 10 / (1 + 9)^2 = 10 / 100 = 1 m/s
  - w3200(3300) = 18 / (1 + (3300 - 3200) / 100)^2 = 18 / (1 + 1)^2 = 18 / 4 = 9 m/s

- The wind speed at Bravo's altitude of 3100 is 14 m/s, so Bravo is stable.

  - w3000(3100) = 10 / (1 + (3100 - 3000) / 100)^2 = 10 / (1 + 1)^2 = 10 / 4 = 5 m/s
  - w3200(3100) = 18 / (1 + (3100 - 3200) / 100)^2 = 18 / (1 + 1)^2 = 18 / 4 = 9 m/s

- Balloons Alpha, Bravo and Gamma are stable. Gamma is the only competitor balloon flying at 3000 altitude, which is lower than Alpha (3300) and Bravo (3100), so the result of the inspection is ['Alpha', 'Bravo'] after sorting.

The BalloonDescended 600 Bravo command registers that Bravo has descended.

The BalloonAscended 650 Delta 3500 command registers that Delta has ascended to 3500 meters.

The InspectBalloons 700 command triggers another inspection.
  - Delta is now the highest competitor at 3500 altitude, and the wind speed there is 2.185 m/s, below the stability threshold. However, Delta was unstable before and only just reached this altitude on time t=650s, precisely 50 seconds before inspection, meaning there was not enough time for Delta to become stable yet (300 seconds).
  - Bravo has previously descended, so the result of the inspection is ['Alpha'].
"""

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
