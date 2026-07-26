Rishabh Anup
Liverpool | Ph: +44 7733738083 | Email: rishabh.anup@gmail.com | github.com/RiSHLEO
PROFESSIONAL SUMMARY
MSc graduate specialising in Unity game development with a track record of shipping complete games
across solo and multiplayer formats. Proficient in C#, gameplay systems architecture, and AI integration,
with published titles on itch.io spanning boss rush, roguelite, and multiplayer genres. Seeking a junior
game programmer role to contribute production-ready systems and grow within a professional studio
environment.
EDUCATION
MSc Data Science and Artificial Intelligence Sept 2024 – Dec 2025
University of Liverpool, Liverpool, UK
B-Tech Electronics and Communication Engineering Aug 2018 – Sept 2022
Sree Chitra Thirunal College of Engineering, Kerala, India
EMPLOYMENT HISTORY
Unity Developer Aug 2022 – Jan 2024
Travancore Analytics, Kerala, India
• Developed Developed interactive AR/VR applications for Meta Quest 2, Meta Quest Pro, and
HoloLens 2 using Unity.
• Built a VR forklift training simulator with realistic driving mechanics, haptic feedback, and object
interaction.
• Ported the simulator from SteamVR (HTC Vive) to standalone VR (Meta Quest 2), ensuring
optimisation and performance improvements.
• Designed and implemented login and authentication systems, integrating APIs to manage user
sessions and interactions.
• Contributed to TwinVerse, a collaborative mixed-reality platform; implemented avatar/scene
selection, login handling, and QR scanning for dynamic model loading using MRTK.
TECHNICAL SKILLS
Engine & Language: Unity (2D/3D), C#, WebGL
Gameplay Systems: State machines, player controllers, combat systems, boss AI, grid-based
movement, object pooling, ScriptableObject-driven architecture, event-based decoupling
Multiplayer: Photon PUN2 — real-time synchronisation, RPCs, leaderboards, match timers
AI: Unity ML-Agents, enemy AI, pathfinding, behaviour design
UI Programming: Unity UI, TextMeshPro, health bars, timers, score systems, HUD design
XR Development: Meta Quest 2, Meta Quest Pro, HoloLens 2, MRTK, SteamVR, AR/VR interaction
Tools & Workflow: Cinemachine, Tilemap, ScriptableObjects, Git, GitHub, itch.io, Google Play
Art & Animation: Sprite integration, Animator controllers, blend trees, particle systems.
PROJECTS
Auto Shooter Roguelite - (Unity, C#, URP, Android/WebGL) [itch.io]
• Architected a ScriptableObject-driven weapon system with 4 weapon types, 3 upgrade tiers each,
and planned evolution paths
• Built a weighted upgrade card system with 4 rarity tiers influenced by a Luck stat, pausing gameplay
to present 3 contextual level-up choices
• Designed a timeline-based WaveManager using WaveData ScriptableObjects, introducing 4 enemy
types over a 10-minute run with stat scaling, pack spawns, and boss triggers
• Implemented 4 enemy archetypes (Walker, SwarmBug, Bloater with chain detonation, Charger with
state machine) and a full object pooling system for bullets, enemies, and XP gems
• Engineered a static GameEvents hub for fully decoupled communication across health, XP,
upgrade, UI, and wave systems
• Integrated Cinemachine 3.x with lookahead, PositionalComposer, and context-sensitive impulse
shake; built UI systems including smooth health/XP bars, rarity-coloured upgrade cards, and run
stats overlays.
Shutdown Protocol – 2D Boss Rush (Unity, C#, WebGL) [itch.io]
• Developed and shipped a complete 2D side-view boss rush within a 13-day Gamedev.js Jam
deadline (theme: Machines)
• Engineered three mechanically distinct bosses using enum-based state machines with multi-phase
behaviour, attack telegraphing, and dynamic difficulty scaling
• Built reusable boss architecture via an abstract BossBase class implementing IDamageable,
UnityEvent hooks, and virtual TakeDamage for per-boss overrides
• Implemented a complete player system including variable-gravity jump, directional melee hitbox, dash
with i-frames, and modular health with invincibility frames
• Developed a sequential boss flow manager handling dynamic boss spawning, inter-boss player
healing, and cross-scene UI rebinding via DontDestroyOnLoad singleton
• Integrated Cinemachine screen shake, hitstop freeze frames, and particle hit effects; shipped as
WebGL with per-boss music crossfading.
Mutation Wars – Multiplayer Strategy (Unity, Photon PUN2, ML-Agents)
• Designed and developed a real-time multiplayer battle game built around a Rock-Paper-Scissors form
mutation dynamic with unique abilities and counters per form
• Architected a state machine managing player form transitions, ability activation, and speed variations
synchronised across networked clients via Photon PUN2
• Integrated RPCs, a live leaderboard, tagging system, and match timer; began ML-Agents integration
for singleplayer AI opponents
• Implemented UI systems including countdown timers, power-up icons, and real-time strategic alert
notifications.
Tower Defense Roguelike (Unity, C#)
• Built a wave-based tower defense game featuring roguelike upgrade paths, XP progression, and
scalable difficulty curves
• Implemented modular combat architecture using projectile inheritance and event-driven systems via
C# Actions
• Designed an XP and levelling system using ScriptableObjects with exponential scaling and level-up
reward handling.