# Fennec fox: custom pet design (2026-12-15, v4). Written BEFORE building, per pack-pet-design-rules.

## Why v1-v3 failed
- I built on the WOLF, a chunky animal with short legs, a ruff and a big muzzle. A fennec is small and slim, and its closest pack animal is the CAT.
- The ears were tall narrow upright blades, so the fennec read as a rabbit. Real fennec ears are WIDE triangles splayed out in a V.
- The eyes were big angry slanted plates. Pack cat and dog eyes are upright, friendly white frames with a big pupil.
- The paint was blotchy because the Cycles AO and gradient made smudges. Pack textures are flat per face: one tone per face, lighter on top, plus a thin light rim.
- The colour was saturated yellow; a fennec is pale buff/cream with a white face.

## Real fennec (photo search: standing, side view)
- **Ears:** enormous, each as tall as the head or taller and about half the head width at the base. They rise from the top back corners of the head, splay outward about 25-30 degrees, and are pale pink-cream inside with white fringe.
- **Head:** small, with a short pointed muzzle, a small black nose and large dark eyes. A dark tear streak runs from the inner eye toward the muzzle.
- **Colour:** a white/cream face mask, throat, chest and belly. The back is pale buff, slightly darker along the spine.
- **Build:** a slim body on fairly long thin legs, with pale paws.
- **Tail:** bushy, about 2/3 of the body length, carried low and ending in a black/dark brown tip.

## Stylised and blocky fennecs (low-poly and voxel searches)
- The ears are wide triangles in a V; that silhouette alone says "fennec".
- They use a pale cream body and a white face, and keep the face simple (dot nose, dark eyes).
- The tail is cream with a dark tip.

## Pack construction: the CAT (Animalcat1, measured in walk_fix/cat_parts.json)
- **Height:** 3.18, from ground -1.595 to ear tip +1.595.
- **Head:** a trapezoid box with NO chamfers, 1.26 wide (top 1.13), 1.05 tall and 1.05 deep. Its front face is at z -1.85.
- **Eyes:** a white box 0.33 x 0.42, 0.04 proud, with a pupil box 0.23 x 0.29 inset in it and 0.02 prouder. Upright, close together.
- **Muzzle:** two cheek squares 0.3 x 0.3, tilted about 10 degrees outward and 0.22 deep, plus a centre chin block, a diamond nose on top and a raised ⊥ mouth line.
- **Ears:** a triangle wedge, 0.55 base, 0.73 tall and 0.18 thick, with the front face stepped.
- **Body:** a 9-point side-profile prism, ±0.53 wide, y -0.81..0.28, z -1.31..0.8.
- **Legs:** front legs are columns 0.3 x 0.5; the hind legs are a thigh plus a shank. Paws are hexagonal pointed slabs 0.45 x 0.19 x 0.75.
- **Tail:** a thin prism chain rising from the rump.
- **Texture:** flat per face, the top lighter and the sides darker, with a thin lighter rim on every edge. No noise.

## Fennec v4 plan (cat construction, our own design)
- **Proportions:** the cat's body and legs, with the head 8% smaller so the ears dominate.
- **Ears:** about 1.25 tall and 0.62 wide at the base, rooted into the head's top corners and splayed outward 24 degrees. Each is a thick wedge (0.17) whose front face is inset into a recessed pink-cream bowl with a cream rim.
- **Head:** the cat's trapezoid box. A knife cut splits a buff top from a white lower face mask (cheeks and jaw).
- **Eyes:** upright white frames, slightly taller than the cat's, with the pupil inset by an even border and no glint. A brown tear streak sits flush below each inner corner, running down toward the cheek pad.
- **Muzzle:** the cat's two tilted cheek pads, white and pushed 0.1 further forward for a pointier fox snout. Add the chin block, a black diamond nose and a ⊥ mouth.
- **Body:** the cat prism, slimmer (±0.5). A knife cut makes the belly and chest white, and a slightly darker saddle strip runs along the spine top.
- **Legs:** the cat's legs, in buff, with cream paws using the pointed hex outline.
- **Tail:** a bushy 3-segment chain from the rump top. It dips down then sweeps back and out, widens to 0.44, and runs into a dark tip piece (no chip).
- **Palette (own):**
  - FUR #e7c493, SADDLE #d4a56b, WHITE #f8f1e4, EARIN #eeb2a0
  - NOSE #2a201c, PUPIL #1c1613, STREAK #8b6040, PAW #f1e2c6, TIP #3b2a21
- **Animation signature:**
  - **Walk:** a light, quick trot with the ears swivelling slightly against the motion and the tail floating behind.
  - **Idle:** the ears swivel independently (listening), then a head tilt, a sniff and a tail flick.
