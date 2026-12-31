# Pictures

The one place Duochrome has colour. A picture sits inside `dc-frame`; everything
outside the frame stays ink and ground. Big things explained in a silly way:
strong colours, thick lines, no fear.

Sizes are for a figure about 110 units tall. On a post that is a 400 x 500
canvas saved at 1080 x 1350.

## Always the same

| Part | Value |
| --- | --- |
| Outline | 5, details 3.5, round ends and joins, `#1d1b2e`. In a small or four-panel picture: 4 and 2.8 |
| Corners | 5 small, 10 most things, 18 big |
| Colour | flat. No gradients, shadows, textures, pastels or greys |
| Lettering | Baloo 2, 800, or 700 for small labels, never under 14. Convert it to outlines in an SVG |

## Colours

Pick two to four per picture. A scene with a whole crew may use more, one
colour per robot.

| Family | Rest | Floors | Small parts |
| --- | --- | --- | --- |
| yellow `#ffd23f` | cream `#fff4dc` | on teal `#14605a` | metal `#c3ccd8` |
| orange `#ff7a3d` | white `#ffffff` | on purple `#5a4bd0` | screen `#c8f0ff` |
| teal `#2bb3a0` | navy `#2a2f8f`, captions and night | on blue `#1c4fb0` | tea, mud `#a8551c` |
| aqua `#7be0d0` | | on navy `#171a5c` | skin `#c98a5b` |
| blue `#2f7bff` | | | plant, yes `#34d17a` |
| pink `#ff9db0` | | | |
| purple `#8a7bff` | | | |
| red `#d81e5b` | | | |

**Morning light** is the one lighting effect: flat rings of sky from the low sun
outward, `#fffbe9` `#ffe68a` `#ffd23f` `#ffb552` `#ff9a62`; a flat `#fff0b0`
strip on the side of each shape that faces the sun; the far build in `#c9571a`
at 32% over the sky; flat floor shadows `#187a6f` on teal.

## Who is in it

- **The robot, in every picture.** Orange, square head 60 x 44 (corner 10),
  body 48 x 42 (corner 8), white plate on the chest, yellow hard hat always on,
  yellow gloves, dark legs. White eyes, dark pupils. A crew adds the same robot
  in other family colours, one tool each.
- **The engineer.** Blue hoodie, grey at the temples. Among the crew they wear a
  white hard hat, so they stand out from the yellow ones.
- **Other people.** Clearly adults, simple faces, one cue each. Never a real
  person, never a child.
- **Machines.** A rounded box with a face, one or two details.
- **Places.** One flat colour, one floor line, at most one big plain shape
  behind. A far build stays faint.
- **Tick smile.** Anything that is sure and wrong wears a tick as its mouth.

## Where it goes

| Place | Frame |
| --- | --- |
| Page | `dc-frame`, 4px on all sides |
| Banner | `dc-frame--hang`: off the top edge, the line on the other three sides |
| Post | no frame. A bottom strip 48 high in `#1d1b2e`: the green tick face and the name, nothing else |

## Check before using one

- The robot is there, the lines are even, the colours are from this page.
- It reads on a phone.
- No logo, no real person, no known character.
- The file holds no metadata and no personal data.
