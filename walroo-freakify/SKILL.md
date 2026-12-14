---
name: walroo-freakify
description: Freakify character faces in an existing Roblox thumbnail, game render, or cartoon image. Give heroes and characters on the winning side bulging eyes and comically long tongues. Give villains and characters in unfortunate situations puffy, droopy, grotesque faces. Use when the user asks to freakify a scene or apply the Walroo face styles.
---

# Walroo Freakify

Edit the supplied image with the image generation tool. Apply a face gag to each character the user wants changed. Use the base image for composition and the user's example images for facial anatomy and expression.

## Choose a face for each character

1. Follow explicit assignments first, including named roles and directions such as “everyone on the left.”
2. Give the **Popped Eyes and Tongue** face to the hero, the good side, or characters having a win, lucky reveal, or upgrade.
3. Give the **Droopy Chud** face to villains, the bad side, and characters depicted as unlucky, defeated, humiliated, or otherwise in an unfortunate situation. A hero in the losing panel of a before-and-after gets this face, while their upgraded counterpart gets the tongue face.
4. Use the role the user gives or that the scene clearly depicts. For an ambiguous group split, ask for assignments only if guessing would materially change the image. For an unassigned solo character, use the tongue face.

Apply the roles individually. Panel position matters when the user assigns a side or the composition clearly shows a before-and-after.

## Popped Eyes and Tongue

- Make both eyes large, round and visibly bulging in 3D, with small pupils, exposed whites and a pinched, wrinkled brow. Keep them seated in the face by default. Add stalks only if requested.
- Add a squashed, upturned nose with two big oval nostrils, then stretch the jaw downward into a huge vertical scream. Show a row of upper teeth over a deep dark mouth.
- Put one broad, glossy pink tongue per character visibly outside and over the lower lip. Give it a subtle center groove and rounded tip. Hang it straight down by default, toward the waist or boots in a full-body shot, and keep the tip in frame when possible. Draw a wavy tongue only when requested.
- Honor gaze direction. For groups, vary the eye aim and jaw proportions while making each tongue easy to see.

## Droopy Chud

- Widen the lower face with bloated, uneven cheeks and heavy sagging jowls. Sculpt three visible stacked chin folds. Use thick eye bags, drooping lids, a wrinkled brow and a squashed nose.
- Give unlucky characters a pinched brow, downward gaze and deep, crooked frown. Give villains a lopsided scowl. For crying, run thick blue cartoon tears from both eyes over the outer cheeks with a few distinct falling drops. Add tears when requested or clearly called for by the scene.
- Keep the face grotesque and cartoonish. Use facial volume and chin folds for the gag. Keep the existing body shape unless the user asks to change it.

## Use the original image references

Use the matching references even when the user supplies only the thumbnail. Look for each image under `references/` relative to this skill first. If an image is absent, use the available Library connector to resolve and materialize its exact Library file ID to a temporary directory. The IDs below refer to the user's originals. When Library access is unavailable, ask the user to attach the needed originals if matching the reference is essential. Use the descriptions for a text-guided edit if the user wants to proceed without the images.

| Image | When to attach | Library file ID |
| --- | --- | --- |
| `tongue-closeup.webp` | Default for Popped Eyes and Tongue | `libfile_fde3_f-4d21d355499481918c048a2fab5017ff_484b5e9b3d948191a9cd13c6ee5d3f21` |
| `droopy-frown.webp` | Default for Droopy Chud | `libfile_fde3_f-101de73e1fd0819190bf5fa28a154fa1_484b5e9b3d948191a9cd13c6ee5d3f21` |
| `droopy-crying.webp` | Droopy Chud with visible tears | `libfile_fde3_f-8e6a9e6d10a08191be00cd4d147b3efc_484b5e9b3d948191a9cd13c6ee5d3f21` |
| `droopy-group.webp` | Two Droopy Chud faces in one panel | `libfile_fde3_f-c5c7dc4dbc548191b1ec077d0431ff99_484b5e9b3d948191a9cd13c6ee5d3f21` |
| `tongue-group.webp` | Multiple Popped Eyes and Tongue faces in one panel | `libfile_fde3_f-6d8fcc79fb5881918e496c34e559fd7d_484b5e9b3d948191a9cd13c6ee5d3f21` |

Attach the base image first. For a solo subject attach the closest matching reference. For a panel with several faces, add its group reference when there is room. When both face styles appear, include at least one example of each. Use the references for facial shapes and expressions. Preserve the scene and each character's identity from the base.

## Edit and check

1. Load the matching original face references using the table above and attach them after the base. In the image prompt, identify the base and describe which reference applies to each character.
2. Identify each target by name or picture position. Preserve each character's hair, ears, helmet, skin color, costume, pose and placement. Preserve the scene, proportions outside the face, props, effects, aspect ratio, and exact text and numbers unless the user requests changes. Draw in the base image's style, with bold outlines and stylized 3D shading for Roblox art. Keep any tongue clear of labels and important props where possible.
3. Inspect the result for skipped figures, misassigned faces, tongues that are still inside mouths, and shifted or misspelled labels. Correct a visible issue with one focused edit when needed. Return the edited image.

For a split with a nervous Bacon and a losing archer on the left, and the upgraded Bacon and two allies on the right, give the two left characters Droopy Chud faces and the three right characters one protruding tongue each. Preserve both rarity numbers and the divider.
