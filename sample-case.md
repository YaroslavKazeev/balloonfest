# Sample Case

## Sample input

Copy and paste into the terminal everything inside single quotes.

```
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
```

## Expected output

```
BalloonAscended=True
BalloonAscended=True
BalloonAscended=True
BalloonAscended=True
SetWindSpeed=True
SetWindSpeed=True
InspectBalloons=['Alpha', 'Bravo']
BalloonDescended=True
BalloonDescended=False
BalloonAscended=True
InspectBalloons=['Alpha']
```

## Explanation

The Init command registers two balloons, Alpha and Bravo, belonging to your team.

The commands BalloonAscended 100 Gamma 3000 and BalloonAscended 101 Delta 3200 register the altitudes of competitor balloons Gamma and Delta. Gamma is at 3000 meters and Delta at 3200 meters.

The commands BalloonAscended 102 Alpha 3300 and BalloonAscended 103 Bravo 3100 register the altitudes of your team's balloons, Alpha and Bravo. Alpha is at 3300 meters, and Bravo is at 3100 meters.

The SetWindSpeed commands set the wind speeds at different altitudes: 10 m/s at 3000 meters, and 18 m/s at 3200 meters.

The InspectBalloons 500 command triggers an inspection.

- Delta has altitude of 3200 is right at the center of a wind stream with speed 18 m/s, therefore that's the minimum speed affecting the balloon and Delta can be deemed as not stable.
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

The BalloonDescended 600 Bravo command registers that Bravo has descended. The first time this command is called for Bravo, it returns True, but the second time it returns False since Bravo is already descended.

The BalloonAscended 650 Delta 3500 command registers that Delta has ascended to 3500 meters.

The InspectBalloons 700 command triggers another inspection.

- Delta is now the highest competitor at 3500 altitude, and the wind speed there is 2.185 m/s, below the stability threshold. However, Delta was unstable before and only just reached this altitude on time t=650s, precisely 50 seconds before inspection, meaning there was not enough time for Delta to become stable yet (300 seconds).
- Bravo has previously descended, so the result of the inspection is ['Alpha'].
