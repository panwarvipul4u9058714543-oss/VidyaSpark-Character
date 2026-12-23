# VidyaSpark 2.5D Interactive Character — Technical Character Specification

**Character:** Caricature Sir Isaac Newton (VidyaSpark 2.5D Interactive AI Tutor)  
**Ultimate Visual Authority (`#1 Original`):** [`references/original/fbc58034a3871f099f91b4a0f9d313b1.jpg`](file:///Users/apple/Downloads/VidyaSpark-Character/references/original/fbc58034a3871f099f91b4a0f9d313b1.jpg)  
**Supporting References:** 20 character sheets cataloged in [`documentation/reference_manifest.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/reference_manifest.md)  
**Target Runtime:** Rive 2.5D Interactive Rig (Vector-First / Optional Hybrid Wig)

---

## 1. Coordinate System & Master Artboard Setup

### 1.1 Source Reference Coordinate Frame (`#1 Original`)
- **File Dimensions:** `700 × 1080 px` JPEG.
- **Watermark Exclusion:** Rows `y = 1000..1079` (`80 px`) are a VectorStock banner — strictly excluded.
- **Active Art Region:** `700 × 1000 px` (`x ∈ [0, 699]`, `y ∈ [0, 999]`, top-left origin `+X right`, `+Y down`).
- **Character Silhouette Bounds (excluding ground shadow):** `x ∈ [1, 695]` (`W = 695 px`), `y ∈ [0, 976]` (`H = 977 px`), aspect ratio `W/H = 0.711`.
- **Ground Shadow Bounds:** `x ∈ [168, 418]` (`W = 251 px`), `y ∈ [945, 999]` (`H = 55 px`), center `(293, 972)`.

### 1.2 Recommended Rive Master Artboard & Normalized Space
To support full-body gestures, celebration jump headroom, and horizontal arm reach (pointing, waving, presenting) without clipping:
- **Rive Artboard Size:** **`1000 × 1000 px`** (square, `1:1`), origin at top-left `(0, 0)`, `+X` right, `+Y` down.
- **Character Root / Ground Pivot (`ROOT_GROUND`):** **`(500, 920)`** — centered horizontally at `x = 500`, resting on ground plane `y = 920` (leaving `80 px` below for ground shadow / foot overshoot and `120 px` above `y = 120` for celebration jump / realization burst rays!).
- **Canonical Rig Character Height (`H_char`):** **`800 px`** (`y = 120` wig crown top → `y = 920` shoe soles).
- **Canonical Rig Character Width (`W_char`):** **`~568 px`** (`x = 216..784`, matching `#1 Original`'s `0.711` W/H ratio in 3/4, or **`~520 px`** symmetric front wig width `x = 240..760`, leaving `240 px` on both sides for full arm extension & pointing!).
- **Normalized Coordinates `(u, v)`:** Throughout this specification, normalized coordinates are expressed relative to `H_char = 1.000` (`v = 0.000` at wig crown top, `v = 1.000` at shoe bottom) and horizontal centerline `u = 0.000` (with `+u` right, `-u` left, scaled by `H_char`). Multiply `(u, v)` by `800` and add `(500, 120)` to convert directly into `1000 × 1000` Rive artboard pixels:
  $$\text{Rive } X = 500 + 800 \cdot u, \qquad \text{Rive } Y = 120 + 800 \cdot v$$

---

## 2. Exact Proportions & Head-to-Body Ratios

### 2.1 Measured Proportions on `#1 Original` (`700 × 1000` art, `H = 977 px`)
All measurements verified by pixel mask analysis on `fbc58034a3871f099f91b4a0f9d313b1.jpg`:

| Anatomical Span | `#1 Original` Pixels | % of `H_char` (`977 px`) | Notes |
|---|---:|---:|---|
| **Total Character Height** (wig top → shoe bottom) | `y = 0..976` (`977 px`) | `100.0%` | Excludes `23 px` lower ground shadow tail |
| **Wig Crown Above Hairline** | `y = 0..155` (`155 px`) | `15.9%` | Dense towering spiral crown |
| **Face Skin Height** (hairline → bottom of chin) | `y = 155..698` (`544 px`) | `55.7%` | Massive pear-shaped caricature face |
| **Face Skin Width** | `x = 83..473` (`391 px`) | `40.0%` *(56.3% of W)* | Tall dome forehead + soft wide jowls |
| **Head + Wig Crown (top → coat collar)** | `y = 0..688` (`689 px`) | **`70.5%`** | **Signature chibi caricature ratio** |
| **Head + Wig Crown (top → chin bottom)** | `y = 0..698` (`699 px`) | **`71.5%`** | Chin overlaps upper cravat band slightly |
| **Side Wig Lowest Hanging Curl** | `y = 0..804` (`805 px`) | `82.4%` | Cascades past shoulders to mid-coat |
| **Body Below Coat Collar** (collar → shoe soles) | `y = 688..976` (`288 px`) | **`29.5%`** | **Head+Wig : Body = `2.39 : 1`** |
| **Body Below Chin** (chin → shoe soles) | `y = 698..976` (`278 px`) | **`28.5%`** | **Total Height = `1.40` Head+Wig units** |
| **Red Coat Torso** (collar → flared coat hem) | `y = 677..875` (`199 px`) | `20.4%` | A-line flared skirt (`W ≈ 420 px` = `43% H`) |
| **Breeches Visible Below Hem** | `y = 865..906` (`42 px`) | `4.3%` | Short puffy twin red domes |
| **White Stockings** | `y = 904..950` (`47 px`) | `4.8%` | Gently tapered calves |
| **Brown Shoes** | `y = 935..976` (`42 px`) | `4.3%` | Low-heeled slip-ons (`W ≈ 99 px` each) |

### 2.2 Reconciled Canonical 2.5D Rig Proportions (`H_char = 800 px`)
To preserve `#1 Original`'s unmistakable iconic silhouette while giving the 2.5D front-neutral rig clean elbow clearance for pointing, waving, and apple-holding gestures (avoiding the severe 54/46 torso drift of `12_28_38` skeleton):
- **Target Head+Wig Ratio:** **`69.0%`** (`v = 0.000..0.690`, i.e., `y = 120..672`, height `552 px`).
- **Target Body Below Collar Ratio:** **`31.0%`** (`v = 0.690..1.000`, i.e., `y = 672..920`, height `248 px`).
- **Target Head+Wig : Body Ratio:** **`2.23 : 1`** (within `1.5%` of `#1 Original`'s `2.39:1` — visually indistinguishable from Tier 1 while solving arm-wig collision!).
- **Pose Bias:** Build the neutral rig **symmetrically Front-Centered (`yaw = 0°`)** with built-in **2.5D Yaw (`-30°..+30°`)** and **Pitch (`-20°..+22°`)** controls — setting `yaw = -22°` immediately reproduces `#1 Original`'s exact 3/4 Left portrait!

---

## 3. Exact Facial Landmarks & Feature Dimensions

### 3.1 `#1 Original` Measured Landmarks vs Canonical Front-Neutral Rig (`800 px` H)

| Facial Feature | `#1 Original` Exact Pixels (`700×1000`) | Normalized `v` (`0..1` of `H_char`) | Canonical Front-Neutral Rig (`1000×1000` artboard, `H=800`) |
|---|---|---|---|
| **Wig Top Crown** | `y = 0` | `0.000` | `y = 120` |
| **Hairline Peak (Forehead Top)** | `y = 155` | `0.159` | `y = 247` (`W_face = 300 px`, `x = 350..650`) |
| **Forehead Wrinkle** | `x = 171..252, y = 338..359` *(full span `x = 128..264`)* | `0.346` | Centered `x = 445..555, y = 396` (wavy M/hump stroke) |
| **Eyebrows** | L: `x=[110,197], y=[365,429]`; R: `x=[211,328], y=[379,429]` | `0.405` | L: `x=[398,482], y=444`; R: `x=[518,602], y=444` (thick tapered dark brown w/ inner feather notches) |
| **Eye Rings (Mauve Orbital Rims)** | L: `x=[125,193]` (`69×105`), R: `x=[241,342]` (`102×122`), avg `cy = 476.3` | `0.487` *(59.1% down face)* | Symmetric ovals `78 × 94 px` outer (`60 × 74 px` inner sclera), ring thickness `~9 px`; centers at `L=(444, 508)`, `R=(556, 508)` (`inter-ocular = 112 px` = `37.3%` face W) |
| **Upper Eyelids (Neutral Default)** | Straight horizontal cut at `y ≈ 440–446` (~22% down sclera) | `0.453` | Skin-filled upper clip inside mauve ring covering top `20–22%` of sclera (`y = 486` crease) — **critical `#1 Original` pensive trait!** |
| **Pupils & Catchlights** | Diameter `18–19 px` (`~22%` of sclera W); catchlight `~4 px` white dot at ~2 o'clock | `0.474` | Diameter `15 px` solid `#060606` circle + `3.5 px` white `#FFFFFF` dot at `(+3.5, -3.0)` offset |
| **Nose** | `x=[140,267]` (`w=128`), `y=[440,619]` (`h=180`), `center=(203.5, 529.5)` | `0.450..0.634` | Bridge starts at `(500, 478)` between eye rings, widens smoothly to bulbous drooping tip & flared nostrils `w = 88 px`, bottom at `y = 620` (projects forward in Z; shifts `±38 px` horizontally under yaw!) |
| **Mouth (Neutral Pout)** | Lower lip `x=[216,264], y=[604,637]` (`w=48, h=33`) | `0.635` | Centered `x = 500, y = 634`, compact width `38 px` (tiny pinched upper line, protruding coral lower lip, tiny chin tick below at `y = 648`) |
| **Chin / Double-Chin Cleft** | `y = 698` (`cleft x ≈ 315`) | `0.714` | `y = 682` (soft rounded jowls widening slightly at `y = 615`, subtle double-chin indentation at bottom center) |

### 3.2 Facial Feature Construction Notes
- **Eye Rings Are NOT Glasses:** Never add a bridge bar or temple arms. Both eyelids clip **inside** the mauve orbital ring's inner contour so the mauve ring stays visible around closed/blinking eyes (`12_28_30`, `Four-pose`).
- **Nose Overlap Priority:** Because the bulbous nose projects significantly forward in 2.5D, it ALWAYS draws **in front of** the inner edges of both mauve eye rings and sclerae, and in front of the upper philtrum.
- **Forehead Wrinkle Behavior:** Moves upward & flattens when brows raise (Surprised/Excited/Realization); deepens & compresses downward when brows furrow (Focused/Curiosity/Skeptical).

---

## 4. Body Landmarks & Joint Pivot Hierarchy

Reconciled from `12_28_38` skeleton topology mapped onto `#1 Original`'s true caricature proportions (`1000 × 1000` Rive artboard, `H_char = 800 px`, Wig Top `y = 120`, Ground `y = 920`):

| Joint / Bone Name | Parent | Normalized `(u, v)` | Rive Artboard `(X, Y)` | Purpose & Rigging Notes |
|---|---|---:|---:|---|
| `ROOT_GROUND` | — | `(0.000, 1.000)` | `(500, 920)` | Master character translation, enter/exit walk travel, scale |
| `GROUND_SHADOW` | `ROOT_GROUND` | `(0.000, 1.000)` | `(500, 920)` | Flat ellipse (`210 × 44 px`), scales down & softens during jump |
| `HIP_PELVIS` | `ROOT_GROUND` | `(0.000, 0.855)` | `(500, 804)` | Center of gravity, bounce/squash-stretch, breathing bob |
| `SPINE_CHEST` | `HIP_PELVIS` | `(0.000, 0.760)` | `(500, 728)` | Torso lean, subtle chest expansion on inhale |
| `NECK_BASE` | `SPINE_CHEST` | `(0.000, 0.695)` | `(500, 676)` | Hidden behind cravat; anchors head pivot |
| `HEAD_PIVOT` | `NECK_BASE` | `(0.000, 0.665)` | `(500, 652)` | **Primary head rotation (roll `±15°`, nod/tilt, 2.5D look controller)** |
| `WIG_BACK_SPRING` | `HEAD_PIVOT` | `(0.000, 0.360)` | `(500, 408)` | Secondary lag/parallax for massive back wig volume |
| `WIG_CURL_L_SPRING` | `HEAD_PIVOT` | `(-0.240, 0.610)` | `(308, 608)` | Pendulum sway/bounce for left hanging sausage ringlets |
| `WIG_CURL_R_SPRING` | `HEAD_PIVOT` | `(+0.240, 0.610)` | `(692, 608)` | Pendulum sway/bounce for right hanging sausage ringlets |
| `SHOULDER_L` *(viewer L)* | `SPINE_CHEST` | `(-0.115, 0.718)` | `(408, 694)` | Left upper-arm pivot tucked behind coat shoulder & side wig |
| `ELBOW_L` | `SHOULDER_L` | `(-0.175, 0.778)` | `(360, 742)` | Elbow hinge (vector/mesh bend crease per `12_28_38`) |
| `WRIST_L` | `ELBOW_L` | `(-0.210, 0.825)` | `(332, 780)` | Ruffled white lace cuff + 5-finger hand swap socket |
| `SHOULDER_R` *(viewer R)* | `SPINE_CHEST` | `(+0.115, 0.718)` | `(592, 694)` | Right upper-arm pivot |
| `ELBOW_R` | `SHOULDER_R` | `(+0.175, 0.778)` | `(640, 742)` | Elbow hinge |
| `WRIST_R` | `ELBOW_R` | `(+0.210, 0.825)` | `(668, 780)` | Ruffled white lace cuff + 5-finger hand swap socket |
| `APPLE_PROP_SOCKET` | `SPINE_CHEST` *(constraint-switchable to `WRIST_L`/`WRIST_R`/`ROOT_GROUND`)* | `(-0.045, 0.745)` | `(464, 716)` | Detachable bitten green apple (`92 × 96 px`); supports 2-hand hold, 1-hand hold, hidden, and gravity drop! |
| `HIP_L` / `HIP_R` | `HIP_PELVIS` | `(∓0.062, 0.875)` | `(450, 820)` / `(550, 820)` | Puffy red breeches upper pivots |
| `KNEE_L` / `KNEE_R` | `HIP_L` / `HIP_R` | `(∓0.062, 0.925)` | `(450, 860)` / `(550, 860)` | Stocking transition / subtle walk bend |
| `ANKLE_L` / `ANKLE_R` | `KNEE_L` / `KNEE_R` | `(∓0.065, 0.968)` | `(448, 894)` / `(552, 894)` | Shoe pivot; ground-contact IK pin during idle/sway |

---

## 5. Full Artwork Hierarchy & Draw Order (Z-Stack)

Listed strictly from **Back (Z = 0, drawn first)** to **Front (Z = Top, drawn last)**:

```text
01. Ground_Shadow_Group               (Flat pale-grey ellipse on ground plane)
02. VFX_Back_Layer                    (Optional celebration confetti behind wig)
03. Wig_Back_Mass                     (Massive rear curl volume + rear bottom sausage rolls; shifts OPPOSITE head yaw)
04. Coat_Back_Skirt                   (Inner dark crimson lining visible beneath flared front skirt hem)
05. Leg_Far / Leg_Near_Group          (Breeches -> Stockings -> Shoes; Z-swap only during walk cycle)
06. Arm_Back_Group (when tucked)      (Upper sleeve -> Lower sleeve + 2 gold cuff buttons -> White ruffle cuff -> Hand)
07. Torso_Coat_Group                  (Flared A-line crimson coat + cel shadows + L/R scalloped pocket flaps + 1 front gold button)
08. Cravat_Jabot_Group                (White neckband + pleated ruffled chest jabot + cool grey fold shadows)
09. Neck_Cylinder                     (Occluded warm peach neck column bridging torso to head during pitch-up)
10. Head_Base_Group
    ├── 10a. Face_Skin_Shape          (Pear-shaped forehead + jowls + subtle double-chin + cel shadows + glossy forehead/cheek/chin highlights)
    ├── 10b. Eye_Left_Group
    │        ├── Eye_Ring_Mauve_L     (Thick dusty-mauve orbital rim)
    │        ├── Eye_Clip_Mask_L      (Clips sclera, pupil, catchlight, and eyelids strictly inside inner mauve ring!)
    │        │    ├── Sclera_White_L
    │        │    ├── Pupil_Black_L + Catchlight_White_L
    │        │    ├── Eyelid_Upper_L  (Skin fill + dark lash crease; default ~22% relaxed droop!)
    │        │    └── Eyelid_Lower_L  (Skin fill + subtle crease for squinting/happy cheek raise)
    │        └── Eye_Happy_Arc_L      (Optional clean curved "^" stroke when fully closed in Proud/Celebrating/Approving)
    ├── 10c. Eye_Right_Group          (Identical clipped structure to Eye_Left_Group)
    ├── 10d. Mouth_Viseme_Group       (12-viseme vector morph/solo group: dark cavity -> tongue -> upper teeth -> lower lip -> outline + chin tick)
    ├── 10e. Forehead_Wrinkle         (Wavy single-stroke brow furrow line)
    ├── 10f. Eyebrows_Group           (L & R thick dark-brown tapered paths with inner feather notches)
    └── 10g. Nose_Group               (ALWAYS on top of eye rings! Bulbous coral-pink nose + underside shadow + glossy bridge & lobe speculars + nostril crease)
11. Wig_Front_Crown_And_Side_Rolls    (Front arch of spiral curls framing forehead + L/R multi-tier horizontal rolls + L/R dangling sausage ringlets)
12. Arm_Front_Group (Gesturing)       (Upper sleeve -> Elbow bend -> Lower sleeve w/ 2 gold buttons -> White lace cuff -> Swappable Hand poses)
13. Apple_Prop_Group                  (Bitten lime-green apple + brown stem + cream bite flesh + glossy highlight; toggles Z between hands as needed)
14. Hand_Front_Fingers_Overlay        (Optional front finger wrap layer when BOTH hands cradle the apple so fingers cleanly overlap the apple silhouette!)
15. VFX_Front_Layer                   (Realization/Excitement gold burst rays, motion ticks for wagging/nodding, confetti foreground, gravity drop lines)
```

---

## 6. Occluded Geometry Requirements

Every element below MUST be drawn cleanly beyond its resting visible boundary so 2.5D head turns, pitch, gestures, and prop detachment never expose gaps:

1. **Full Face Skin Behind Wig & Nose:** Extend the peach face silhouette `~25–30 px` outward behind the inner edges of the front wig curls so head yaw (`±30°`) reveals solid cheek/temple skin rather than empty white gaps.
2. **Hidden Neck Cylinder Behind Cravat:** Draw a solid peach neck column (`y = 650..700`) tucked behind the white cravat so Pitch-Up (`+22°`) and head tilts cleanly expose the throat/chin underside (matching `12_27_57` Row 1).
3. **Full Upper Coat & Chest Behind Cravat & Apple:** Complete the crimson coat front, lapel fold, and single gold button underneath the apple and hands so gestures without the apple (`Waving`, `Surprised`, `Pointing`, `Celebrating`) look 100% finished.
4. **Full Upper Sleeves Behind Hanging Side Wig Curls:** Both red upper sleeves MUST connect cleanly all the way into `SHOULDER_L`/`SHOULDER_R` behind the dangling wig ringlets so raising arms (`Waving`, `Fist pump`, `Surprised`) never detaches the shoulder seam.
5. **Complete Sclera Behind Eyelids & Nose:** Draw full oval white sclerae inside both mauve eye rings even though the nose overlaps the inner rim and upper eyelids cover the top 22% at rest — required for wide-eyed `Surprised` and lateral head turns.
6. **Complete Wig Back Mass Behind Head:** Solid closed back-wig curl silhouette extending behind the head and shoulders so when the head yaws left/right or pitches down, the back curls expand seamlessly behind the turning skull.
7. **Upper Breeches Under Flared Coat Hem:** Extend the red breeches `~25 px` upward inside the coat skirt so walking, jumping (`Celebrating`), and torso squash-stretch never expose a gap between coat hem and legs.

---

## 7. Authoritative Sampled Hex Color Palette

All authoritative hex values below were sampled directly from `#1 Original` (`fbc58034a3871f099f91b4a0f9d313b1.jpg`) using verified clean-region medians, with `12_28_42` AI swatch deviations noted for reference:

### 7.1 Skin, Nose, Mouth & Eyes
| Color Role | Authoritative Hex (`#1 Original`) | RGB | AI Swatch (`12_28_42`) Note |
|---|---|---|---|
| **Skin Base (Warm Peach)** | `#F9B785` | `(249, 183, 133)` | Close (`#FDAC73` slightly more orange) |
| **Skin Glossy Highlight** | `#FFC59E` | `(255, 197, 158)` | Forehead vertical pill, cheek crescent, chin highlight |
| **Skin Mid-Shadow** | `#EAA56E` | `(234, 165, 110)` | Temple rim, jaw rim, lower cheek soft band |
| **Skin Deep Shadow** | `#CC905D` | `(204, 144, 93)` | Glabella/brow furrow (`#D48C5C`), under-chin crease (`#B8703C`) |
| **Upper Eyelid Skin** | `#F7BA8D` | `(247, 186, 141)` | Matches warm skin inside mauve orbital rings |
| **Nose Base (Coral Pink)** | `#F07F71` | `(240, 127, 113)` | Close (`#FC8279` slightly brighter) |
| **Nose Glossy Highlight** | `#F9A8A2` | `(249, 168, 162)` | Bridge streak & right bulb pill (optional `#FFFFFF` tiny spec dot) |
| **Nose Underside Shadow** | `#D36359` | `(211, 99, 89)` | Lower nostril & tip underside cel band |
| **Lower Lip Pink** | `#E77D72` | `(231, 125, 114)` | Pursed pout lip |
| **Mouth Interior Cavity** *(from `12_28_25`)* | `#3B0B10` | `(59, 11, 16)` | Deep maroon-burgundy inside open visemes |
| **Tongue Pink** *(from `12_28_25`)* | `#F78A84` | `(247, 138, 132)` | Open visemes (`A`, `O`, `L`, `TH`, `Speaking`) |
| **Teeth White** *(from `12_28_25`)* | `#FFFFFF` | `(255, 255, 255)` | Upper teeth bar (`E EE`, `F V`, `S Z`, `L`, `TH`) |
| **Eye Orbital Ring (Dusty Mauve)** | `#8C7D92` | `(140, 125, 146)` | **Cooler than `12_28_42` `#997D89`** — use `#8C7D92`! |
| **Eye Ring Shadow** | `#847989` | `(132, 121, 137)` | Subtle upper/outer socket shade |
| **Eye Sclera White** | `#FFFFFF` | `(255, 255, 255)` | Pure white |
| **Eye Pupil Black** | `#060606` | `(6, 6, 6)` | Solid black circle w/ `#FFFFFF` circular catchlight |
| **Eyebrows (Dark Espresso)** | `#3B2D30` | `(59, 45, 48)` | Deep charcoal-brown (edge `#5C3F37`) |
| **Master Ink Outlines** | `#110801` | `(17, 8, 1)` | Crisp near-black warm ink (`#0C0000`–`#1F110E`) |

### 7.2 Powdered Wig, Outfit, Apple Prop & Ground
| Color Role | Authoritative Hex (`#1 Original`) | RGB | AI Swatch (`12_28_42`) Note |
|---|---|---|---|
| **Wig Highlight (Pale Silver)** | `#EBE3E0` | `(235, 227, 224)` | Top ridges of upper & right-side curls |
| **Wig Base (Cool Silver-Taupe)** | `#D3C4BE` | `(211, 196, 190)` | **Cooler than `12_28_42` `#C3A599`** — avoid beige drift! |
| **Wig Mid-Shadow** | `#B6AAA4` | `(182, 170, 164)` | Undersides of horizontal curl rolls |
| **Wig Deep Spiral Core Shadow** | `#96847C` | `(150, 132, 124)` | Hollow recessed spiral centers & deep crevices |
| **Coat Red Base (Rich Crimson)** | `#AB1308` | `(171, 19, 8)` | **Deeper than `12_28_42` `#C61C07`** — keep rich crimson! |
| **Coat Red Highlight** | `#CA1912` | `(202, 25, 18)` | Subtle top-shoulder & outer-sleeve accent |
| **Coat Red Deep Shadow** | `#8B130E` | `(139, 19, 14)` | Under cravat, sleeve creases, coat overlap, breeches top |
| **Gold Buttons Base** | `#F1AE38` | `(241, 174, 56)` | Highlight `#FEB739`, shadow `#EA9E15` |
| **Cravat / Cuffs / Stockings White** | `#F8EFF0` | `(248, 239, 240)` | Soft warm-white fabric (avoids stark glare against sclera) |
| **Cravat / Stockings Fold Shadow** | `#DBC6C7` | `(219, 198, 199)` | Soft dusty-lavender-grey fabric crease shadow |
| **Shoe Upper (Dark Chestnut)** | `#4D300F` | `(77, 48, 15)` | Deep warm brown leather |
| **Shoe Sole & Heel (Mid Brown)** | `#87604C` | `(135, 96, 76)` | Slightly lighter leather welt/heel (`#845528`) |
| **Apple Green Base (Lime)** | `#ADD750` | `(173, 215, 80)` | Iconic crisp Granny Smith lime |
| **Apple Green Highlight** | `#D3F482` | `(211, 244, 130)` | Specular oval pill (`#FEFCD6` bright core) |
| **Apple Green Shadow** | `#88A830` | `(136, 168, 48)` | Left/bottom crescent shadow band |
| **Apple Bite Flesh Cream** | `#FBFBDD` | `(251, 251, 221)` | Crisp scalloped bite cutout at upper-right |
| **Apple Stem Brown** | `#43321A` | `(67, 50, 26)` | Short curved top stem |
| **Ground Shadow Ellipse** | `#C1B8B9` | `(193, 184, 185)` | Flat neutral warm-grey (`~35%` alpha if over colored UI bg!) |

---

## 8. Lighting Direction, Shading & Linework System

- **Primary Key Light:** **Top-Left → Bottom-Right (~45° elevation)** (confirmed consistently across `#1 Original` and `12_28_42` directional arrow). Note: On `#1 Original`, glossy specular highlights appear on the forehead center-right, right cheek, nose bridge/bulb, and upper-right apple surface (giving a slightly front-top-left-to-front-right glossy wrap typical of editorial vector caricatures).
- **Shading Technique:** **Hard-edged 2-tone to 3-tone Vector Cel Shading** — NO Gaussian blurs, NO painterly grain, NO noise textures.
  - **Skin:** Flat base (`#F9B785`) + outer crescent mid-shadow (`#EAA56E`) along far jaw & hairline + deep crease accents (`#CC905D`) under brows & chin + clean vector pill highlights (`#FFC59E`) on forehead, cheek, and chin.
  - **Nose:** Smooth rounded coral base (`#F07F71`) + bottom crescent shadow (`#D36359`) + elongated glossy highlight streak along bridge and rounded pill highlight on bulbous lobe (`#F9A8A2`).
  - **Wig:** Each curl roll has a crisp pale top highlight band (`#EBE3E0`), silver-taupe body (`#D3C4BE`), lower underside shadow (`#B6AAA4`), and recessed dark spiral core (`#96847C`).
  - **Coat:** Flat crimson (`#AB1308`) with hard-edged darker crimson (`#8B130E`) under collar, sleeves, pocket flaps, and hem folds.
  - **Rim Light:** None (clean dark ink outlines provide full figure-ground separation against light or dark VidyaSpark UI backgrounds!).
- **Ink Outline Hierarchy (scaled for `1000 × 1000` Rive artboard):**
  - **Primary Silhouette Outlines** (wig outer contour, face contour, nose, coat, sleeves, shoes, apple): **`2.2–2.6 px`** solid `#110801` with round caps & round joins.
  - **Secondary Internal Lines** (eye rings, coat pockets, cravat folds, wig roll divisions): **`1.6–2.0 px`** solid `#110801`.
  - **Fine Detail Lines** (wig curl spiral hatching ticks, forehead wrinkle, knuckle creases, chin tick): **`1.0–1.4 px`** tapered strokes.

---

## 9. 2.5D Depth Cues & Parallax Mechanics

To achieve convincing 2.5D head rotation (`HeadYaw ∈ [-1, +1]` ≈ `±28°`, `HeadPitch ∈ [-1, +1]` ≈ `±20°`) matching `12_27_57` / `12_28_01` without 3D meshes:

### 9.1 Layer-by-Layer Parallax Multipliers (Relative to `HeadYaw` / `HeadPitch` = `1.0`)
| Layer | Horizontal Shift (`ΔX` at `Yaw = +1`) | Vertical Shift (`ΔY` at `Pitch = +1` Up) | Scale / Shape Transform |
|---|---:|---:|---|
| **`Nose_Group`** *(highest Z)* | **`+36 px`** | **`-26 px`** | Bulb shifts across far eye inner rim; underside nostrils expose on Pitch-Up, tip droops over mouth on Pitch-Down |
| **`Mouth_Viseme_Group`** | `+24 px` | `-20 px` | Slight horizontal width compression (`scaleX → 0.90`) on far side |
| **`Eye_Left` / `Eye_Right`** | `+22 px` | `-22 px` | Far eye narrows horizontally (`scaleX → 0.78`), near eye widens slightly (`scaleX → 1.04`) — matches `#1 Original` `69 px` vs `102 px` eye-ring foreshortening! |
| **`Eyebrows` & `Wrinkle`** | `+22 px` | `-22 px` | Follows eye compression ratios |
| **`Face_Skin_Shape`** | `+10 px` | `-10 px` | Subtle cheek contour morph: near cheek flattens slightly, far cheek rounds out; chin underside expands on Pitch-Up |
| **`Wig_Front_Rolls`** | `+6 px` *(near side expands, far side compresses)* | `-8 px` | Near-side roll stack widens (`scaleX → 1.12`), far-side roll stack narrows (`scaleX → 0.72`) and slides closer to face edge |
| **`Wig_Back_Mass`** *(lowest Z)* | **`-22 px`** *(counter-shifts!)* | **`+18 px`** *(counter-shifts!)* | Exposes back curl mass on trailing side; rolls crown forward on Pitch-Down (`ΔY = +24 px`) |
| **`Cravat` & `Torso`** *(20% coupled follow)* | `+6 px` | `-3 px` | Subtle upper-chest counter-turn for organic life |

---

## 10. Functional Animation & Control Ranges

Designed directly for Rive State Machine inputs (cursor tracking, audio lip-sync, AI tutor emotional states, and educational triggers):

| Control / Axis | Input Range | Physical / Visual Range | Primary Reference |
|---|---|---|---|
| **Eye Gaze X (`lookX`)** | `-1.0 .. +1.0` | Pupil travel `±14 px` inside `60 px` inner sclera (clamped inside inner mauve ring edge with `≥4 px` safety margin!) | `12_28_30` Gaze Grid, `Four gaze poses` |
| **Eye Gaze Y (`lookY`)** | `-1.0 .. +1.0` | Pupil travel `±16 px` vertically (clamped below upper eyelid line) | `12_28_30` Gaze Grid |
| **Eyelid Aperture (`blink` / `lidOpen`)** | `0.0` (closed) .. `0.78` (default relaxed) .. `1.0` (wide open) | `0.78` reproduces `#1 Original` relaxed upper lid; `0.0` closes smoothly (`140 ms` snap blink); `Squint` raises lower lid `+14 px` | `#1 Original`, `12_28_30` Eyelids, `Four-pose` |
| **Eyebrow Height & Tilt** | `-1.0 .. +1.0` per brow | Vertical travel `±14 px`, rotation `±18°`, independent L/R asymmetry for `Curious`, `Skeptical`, `Concerned`, `Focused` | `12_28_30` Brows, `12_28_06` Expressions |
| **Head Yaw (`headYaw`)** | `-1.0 .. +1.0` | `±28°` fake-3D parallax (`-0.75` ≈ `#1 Original` 3/4 Left pose!) | `12_27_57`, `12_28_01`, `12_27_51` |
| **Head Pitch (`headPitch`)** | `-1.0 .. +1.0` | `-20°` (down) to `+22°` (up) | `12_27_57`, `12_28_01` |
| **Head Roll (`headRoll`)** | `-1.0 .. +1.0` | `±15°` bone rotation around `HEAD_PIVOT` with delayed wig-curl spring swing (`±10°`) | `12_28_46`, `12_28_15` |
| **Lip-Sync Visemes (`visemeId`)** | `0 .. 11` (12 discrete or blended states) | `0:Neutral, 1:MBP, 2:A, 3:EE, 4:O, 5:OO, 6:FV, 7:L, 8:TH, 9:SZ, 10:Smile, 11:Speaking` | `12_28_25` Viseme Sheet |
| **Core Mood / Expression States** | Enum / Trigger | `Idle (Pensive)`, `Happy`, `Curious`, `Thinking`, `Confused`, `Surprised`, `Concerned`, `Excited`, `Realization`, `Encouraging`, `Proud`, `Focused`, `Listening`, `Skeptical`, `GentleCorrection` | `12_28_06`, `Powdered Wig Emotion` |
| **Arm & Hand Gesture Triggers** | Trigger / State | `HoldApple (Idle)`, `Wave`, `PointLeft`, `PointRight`, `FingerUp (Aha/Hint)`, `ChinTap (Think)`, `CupEar (Listen)`, `OpenPalm (Explain/Encourage)`, `ThumbsUp (Approve)`, `FistPump`, `GentleWag (Correction)`, `DropApple (Gravity Demo)`, `CelebrateJump`, `Enter`, `Exit` | `12_28_11`, `12_28_15`, `12_28_46–54`, Tier 2 sheets |
| **Apple Prop Mode (`appleState`)** | Enum (`0..4`) | `0:BothHands (Idle)`, `1:LeftHandOnly (Explaining/Thinking)`, `2:RightHandOnly (Curiosity)`, `3:Dropping (Gravity Demo)`, `4:Hidden (Free Gestures)` | `#1 Original`, `Giant-face`, `Six-pose` |
| **Idle Micro-Life (Continuous)** | Looping Timeline | Breathing (`3.6 s` cycle: chest `±3 px`, shoulders `±2 px`, subtle coat hem sway), Auto-blink (`3.5–5.5 s` randomized), Subtle weight sway & wig-curl spring trail | `Four-pose`, `12_28_46` |

---

## 11. Engineering Recommendation: Vector vs Raster vs Hybrid

**Recommended Architecture: 100% Native Rive Vector (Primary Recommendation)**  
- **Why:** `#1 Original` (`fbc58034a3871f099f91b4a0f9d313b1.jpg`) is literally a **flat cel-shaded 2D vector illustration** (VectorStock #22653990). Every single surface — skin, nose, mauve eye rings, coat, cravat, shoes, apple, and wig curls — consists of solid flat fills, crisp cel shadow shapes, glossy vector pill highlights, and uniform dark ink strokes.
- **Advantages:** Resolution-independent crispness on Retina/4K displays, ultra-small `.riv` runtime payload (`< 150–300 KB`), seamless vertex-morphed visemes & eyebrows, silky-smooth 2.5D head parallax, and zero texture-seam artifacts when arms/elbows bend.
- **How to Tame the Wig Complexity in Pure Vector:** Author the wig as **7 clean modular vector groups** (1. `Wig_Back_Mass`, 2. `Wig_Crown_Top`, 3. `Wig_Rolls_Upper_L`, 4. `Wig_Rolls_Upper_R`, 5. `Wig_Ringlets_Bottom_L`, 6. `Wig_Ringlets_Bottom_R`, 7. `Wig_Inner_Shadow_Band`) using clean hand-crafted Bezier spirals (~60–90 intentional vector shapes, NOT raw auto-trace). Each cluster moves with its own parallax multiplier and spring bone!
- **When to Use Hybrid Fallback:** Only if authoring time/path complexity on the wig becomes a hard constraint — in that case, keep **100% native Rive vector** for the entire face, eyes, brows, nose, mouth/visemes, torso, arms, hands, legs, shoes, and apple, and render ONLY the **wig sub-clusters** as high-resolution (`2×`) transparent PNG assets bound to Rive meshes/bones with matching `#110801` stroke weight and `#D3C4BE` silver-taupe palette.
