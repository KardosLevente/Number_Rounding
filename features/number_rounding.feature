Feature: Szám kerekítése
Mint felhasználó
Szeretnék kerekíteni egy számot egy adott tizedesjegyre
Hogy pontosabb számításokat végezhessek

Scenario: rounding a number up
Given the value of number "<number>"
And number of decimal places "<decimal>"
When I'm rounding the number "<answer>"

Examples:
|number| decimal |answer|
| 3.7 | 0 | 4 |
| 3.2 |  0 | 3 |
| 3.45|  1 | 3.5 |
| 3.456| 2 |3.46  |
| 3.5 |  0 |4 |
| -3.7 | 0 |-4 |
| -3.2 | 0 |-3 |