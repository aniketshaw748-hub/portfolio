/* ============================================================================
   ★  PORTFOLIO CONFIG  —  EDIT THIS ONE FILE TO UPDATE YOUR WHOLE SITE  ★
   ----------------------------------------------------------------------------
   You don't need to touch the HTML pages. Change the values below, save, refresh.
   Rules of thumb:
     • Keep the quotes "" around text.   • Keep the commas at the end of lines.
     • To publish a video, paste its URL into that work's  video: "..."
   After editing, publish with:  git add -A   →   git commit -m "update"   →   git push
   (The site auto-redeploys from GitHub.)
   ============================================================================ */
window.PORTFOLIO_CONFIG = {

  /* ── CONTACT ──────────────────────────────────────────────────────────── */
  email: "aniketshaw748@gmail.com",
  calendly: "https://calendly.com/aniketshaw748/let-s-meet",  // "Book a call" button — set "" to hide it
  socials: {
    instagram: "https://www.instagram.com/aniikettt_3/",
    linkedin:  "https://www.linkedin.com/in/aniket-shaw-a10478368/",
    youtube:   "https://www.youtube.com/@KavyaanYT",
    github:    "https://github.com/aniketshaw748-hub"
  },

  /* ── ABOUT / BIO ──────────────────────────────────────────────────────────
     Each line is one paragraph in the About section.                         */
  bio: [
    "I'm Aniket, a creative engineer: I write films in code and build the tools I make them with. I direct AI coding agents through every frame: hand-lettered type on springs, low-poly 3D and motion design, rendered straight from code.",
    "The tools come from problems I actually had: a dictation app that gets my names right, a review room where notes on a cut go straight to the agent fixing it, exam topics turned into reels. Each one works on this page.",
    "I still cut by hand too: music films, short-form edits and narrative work for creators and brands. That work starts with performance, pacing and rhythm."
  ],
  bioMeta: "Based in Kolkata, IST / working in English and Hindi",
  experience: "3+ yrs editing · 2.6M+ peak views",  // credibility line + the About stats
  tagline: "Creative engineer.",                    // the hand-lettered headline; its last word is red
  taglineLabel: "Aniket Shaw / I write films in code and build the tools I make them with",

  /* ── TOOLS I BUILT ────────────────────────────────────────────────────────
     The middle row of doors on the home page. Each door opens a working room
     from rooms.html: `room` is that room's id (see `rooms` below).
        poster : image in assets/posters/ without .webp (or a full path, e.g. assets/stills/...)
        count  : the small badge, top right                                    */
  builds: [
    { room: "myna",   name: "Myna",           poster: "assets/stills/room-myna.webp",   count: "Win + Android", line: "Dictation that gets my names right. Talk, and it types." },
    { room: "review", name: "Review Room",    poster: "assets/stills/room-review.webp", count: "108 notes",     line: "Notes on a cut go straight to the agent fixing it." },
    { room: "sloppy", name: "Sloppy Studies", poster: "assets/stills/room-sloppy.webp", count: "87 reels",      line: "Exam topics turned into reels drawn in code." },
    { room: "sat",    name: "More tools",     poster: "tool-more",   count: "+6",            line: "SatQuery, BeamLock, A-stack, Bunk-o-Meter, Wapsi, CampusCore and smaller builds." }
  ],
  /* Every room, in the order of the tabs across the top of an open tool.
     The id must match a <section id> in rooms.html. The same facts feed the
     home page's index, its structured data and llms-full.txt
     (python tools/build_seo.py), so keep them true and plain.
        problem : the problem it solves, in first person
        what    : what it is, in one line
        proof   : the one fact that backs it
        url     : where it lives (empty if it only runs on the page)
        os      : where it runs, for software that installs            */
  rooms: {
    myna:   { name: "Myna", problem: "Voice typing kept getting my names wrong.", what: "Dictation for Windows and Android with a speech model fine-tuned on my voice.", proof: "Free on Windows and Android; the Android keyboard is open source.", url: "https://getmyna.pages.dev", os: "Windows, Android" },
    review: { name: "Review Room", problem: "Telling an agent what to fix in a video took too long.", what: "A review app for video: timecoded notes and drawings that the AI agent which made the cut reads and fixes.", proof: "108 notes closed, 69 of them by the agent.", url: "" },
    sloppy: { name: "Sloppy Studies", problem: "Exam answers were buried in notes nobody reads.", what: "Exam topics turned into short reels, every frame drawn in code.", proof: "87 reels, one exam question each.", url: "https://sloppy-studies.pages.dev" },
    sat:    { name: "SatQuery AI", problem: "A satellite image tells most people nothing.", what: "Ask plain-language questions about a satellite image; it answers on your device and shows how it worked it out.", proof: "ISRO problem statement 26167, Smart India Hackathon 2026.", url: "https://satq.pages.dev" },
    beam:   { name: "BeamLock AI", problem: "A camera had to stay locked on a moving laser.", what: "A tracker that keeps a camera locked on a moving laser beacon, and keeps predicting it when the beam is blocked.", proof: "ISRO problem statement 26169, Smart India Hackathon 2026.", url: "" },
    astack: { name: "A-stack", problem: "My agents kept repeating the same mistake.", what: "The memory for my AI coding agents: a mistake corrected once becomes a rule every agent follows.", proof: "584 lessons kept, 184 commits in 25 days.", url: "" },
    bunk:   { name: "Bunk-o-Meter", problem: "I never knew how many classes I could skip.", what: "An Android app that works out how many lectures you can miss and stay above 75% attendance.", proof: "Android app, open source.", url: "https://bunkometer.pages.dev", os: "Android" },
    wapsi:  { name: "Wapsi", problem: "A first salary comes with a tax form nobody explains.", what: "Explains a first salary's tax form in plain words and works out what comes back.", proof: "Top 250, Build What Moves India. Built with Abdul Basit Siddiqui.", url: "https://wapsi-amber.vercel.app" },
    campus: { name: "CampusCore", problem: "ChatGPT did not know my college's syllabus.", what: "An assistant that answers from my college's own material, with an exam mode.", proof: "3rd place, GDG on Campus TechSprint 2025.", url: "https://campuscore.onrender.com" },
    more:   { name: "Smaller builds", problem: "", what: "MCQ Lens, Exam Quest, Groundtruth, MCPBuilder.ai and more small builds, with proof links.", proof: "", url: "" }
  },

  /* ── PICK YOUR POISON ─────────────────────────────────────────────────────
     The opening offers one door per style (the "category" of each film below):
     big doors for the films written in code, a smaller row for the work cut by
     hand. One line of description per style. Styles with no films are hidden. */
  poisons: {
    animation:   "Low-poly 3D, comic, hand-drawn and letter-art films, built in code.",
    graphics:    "Launch films, spots and explainers, every frame written in code.",
    experiments: "Hand-lettered type, procedural shorts and frame-by-frame studies.",
    ai:          "Music videos and shorts where every frame is generated and every cut is human.",
    shorts:      "Fast-cut news shorts with animated captions, built for the scroll.",
    motion:      "After Effects motion-graphics loops.",
    narrative:   "Story-led edits, long and short, mixing real footage, motion and AI b-roll."
  },

  /* The picture on a film door, when it should not be the style's first film
     (poster name in assets/posters/, without .webp). The door still opens on the
     style's first film.                                                       */
  doorPoster: {
    graphics: "claude-showreel",
    motion:   "motion-02"
  },

  /* ── TOOLS (grouped) ──────────────────────────────────────────────────────
     Each "GROUP NAME": [ list of tools ]. Add/remove groups or tools freely. */
  tools: {
    "AI STACK":      ["Seedance", "Kling", "Veo", "Higgsfield", "Google Flow", "Nano Banana", "GPT Image", "ElevenLabs", "Suno", "Topaz"],
    "EDIT / MOTION": ["Premiere Pro", "After Effects"],
    "CODE":          ["Claude Code", "HyperFrames", "Canvas 2D", "three.js", "Blender by script"]
  },

  /* ── WORK / VIDEOS ────────────────────────────────────────────────────────
     One { ... } per film. Each film appears behind its style's door, in array
     order; the first film of a style is that door's poster.
     To ADD a film: copy a line, change the values.
        category    : written in code: "animation" | "graphics" | "experiments"
                      cut by hand:     "ai" | "shorts" | "motion" | "narrative"
        orientation : "landscape" (16:9), "portrait" (9:16) or "square" (1:1)
        poster      : image filename inside assets/posters/  (without ".webp")
        title       : shown with the film
        foot        : short descriptor shown under the title
        video       : a YouTube / Vimeo URL, or an .mp4 in assets/films/ ("" = "coming soon")
        alt         : description for accessibility
        process     : optional note about how the work was made
        audio       : false for a film with no sound (hides "Play with sound")
        credit      : the artist whose style a film follows; shown as "Inspired by <credit>'s style"
        creditUrl   : a link to that artist
     Door counts update automatically.                                          */
  works: [
    { category:"animation", orientation:"landscape", poster:"halfway-to-paris", title:"Halfway to Paris", foot:"low-poly 3D · 2:00", video:"assets/films/halfway-to-paris.mp4", alt:"A low-poly 3D bedroom at night, lit by fairy lights", process:"A long-distance couple on a call, and a Paris trip she doesn't see coming. Low-poly 3D, staged, lit and cut in code." },
    { category:"animation", orientation:"landscape", poster:"blueberry-letters", title:"Blueberry Letters", foot:"WebGL letter art · 0:58", video:"assets/films/blueberry-letters.mp4", alt:"A bunch of blueberries drawn from thousands of tiny letters", process:"A field, a bush, a bunch, a single berry: every object drawn from thousands of copies of its own first letter, in WebGL, animated on twos like anime." },
    { category:"animation", orientation:"landscape", poster:"bunk-o-meter", title:"Bunk-o-Meter: Launch Film", foot:"2D comic animation · music · 0:56", video:"assets/films/bunk-o-meter.mp4", alt:"A comic-book student running late down a college corridor", process:"A launch film for my attendance app: a comic-book world of late arrivals, unanswered proxy calls and the 75% maths, every panel and puppet drawn in code, cut to music and sound design." },
    { category:"animation", orientation:"landscape", poster:"the-night-before", title:"The Night Before", foot:"hand-drawn animation · original score · 1:02", video:"assets/films/the-night-before.mp4", alt:"A hand-drawn student climbing a colour mountain of exam units", process:"The night before a semester exam, from the one who hasn't started to dawn at the exam hall. No voiceover: hand-drawn in Canvas code and cut on the beat of an original synthesised score." },
    { category:"animation", orientation:"landscape", poster:"crossing", audio:false, title:"Crossing", foot:"Blender previs · 0:26", video:"assets/films/crossing.mp4", alt:"A low-poly 3D city crossing", process:"A 3D previs, staged, lit and animated in Blender by script." },

    { category:"graphics", orientation:"landscape", poster:"second-brain", title:"Second Brain", foot:"motion design · voiceover · 0:31", video:"assets/films/second-brain.mp4", alt:"Ink type on warm paper reading: I don't take notes. My laptop does.", process:"I don't take notes. My laptop does. A 31-second spot about the system that files my whole day into a wiki every night, built as one continuous world where every beat is a match cut, written in code." },
    { category:"graphics", orientation:"landscape", poster:"iso-v11", title:"The Whole Programme", foot:"isometric explainer · voiceover · 0:45", video:"assets/films/iso-v11.mp4", alt:"A line-art isometric road of desks, gates and conveyor belts in lilac and purple", process:"A 45-second product explainer for Hapie AI: coding agents make one developer faster, and the rest of the programme still waits. A line-art isometric world drawn in code and cut on the beat grid of the music. This is the eleventh version." },
    { category:"graphics", orientation:"landscape", poster:"satquery", title:"SatQuery AI", foot:"SIH 2026 · product demo · 5:03", video:"assets/films/satquery.mp4", alt:"Ask the Earth a question. Get an answer you can audit.", process:"Our Smart India Hackathon 2026 entry for ISRO: ask a satellite image a plain-English question and get an answer you can audit. Documentary visuals for the problem, a code-built flowchart of how it works, and the real app on screen." },
    { category:"graphics", orientation:"landscape", poster:"beamlock", title:"BeamLock AI", foot:"SIH 2026 · explainer · my voice · 4:22", video:"assets/films/beamlock.mp4", alt:"An animated curve tracing a laser beacon on black", credit:"3Blue1Brown", creditUrl:"https://www.youtube.com/@3blue1brown", process:"Our Smart India Hackathon 2026 entry for ISRO: a camera that finds and follows a laser beacon to align free-space optical links. A documentary opening, then the maths animated in code, on my own voiceover." },
    { category:"graphics", orientation:"landscape", poster:"claude-showreel", title:"Claude Showreel", foot:"code motion design · 0:15", video:"assets/films/claude-showreel.mp4", alt:"A motion-design showreel card titled Claude, Motion Designer", process:"Fifteen seconds of kinetic type, shape morphs, 3D depth and data in motion, every frame written in code." },
    { category:"graphics", orientation:"landscape", poster:"automcp-launch", title:"AutoMCP Launch Film", foot:"launch film · voiceover · 0:54", video:"assets/films/automcp-launch.mp4", alt:"An orange code card from the AutoMCP launch film", process:"Every AI agent wants an MCP server; nobody wants to write one. A launch film for AutoMCP, my tool that turns a repo into one, with a camera that never stops and scenes that morph into each other, written in code." },

    { category:"experiments", orientation:"landscape", poster:"sit-still", credit:"Rossigan", creditUrl:"https://www.instagram.com/rossigan_art/", title:"Sit Still", foot:"kinetic type · two voices · 0:40", video:"assets/films/sit-still.mp4", alt:"Hand-lettered red and blue words bouncing on a black ground", process:"A writer tells the words to sit still and do their one job. The words won't, and each one acts out its meaning. Every letter is a hand-drawn stroke on its own spring, written in code, with two AI voices." },
    { category:"experiments", orientation:"landscape", poster:"painting-relights", audio:false, title:"A Painting That Relights", foot:"code painting · silent · 0:16", video:"assets/films/painting-relights.mp4", alt:"A rider on a horse crossing a poppy field in front of a low sun, painted in brush strokes", process:"A 3D stage built in code, painted stroke by stroke, then the sun moves and every stroke stays where it was. 2,708 lines of code and 34,843 brush strokes. No photos and no image models." },
    { category:"experiments", orientation:"square", poster:"study-one-circle", credit:"oxime.fx", creditUrl:"https://www.instagram.com/oxime.fx/", audio:false, title:"One Circle", foot:"original film · silent · 0:42", video:"assets/films/study-one-circle.mp4", alt:"A red circle on paper, handed from shot to shot", process:"An original film built on the cut points of an oxime.fx reel: one circle handed on through match cuts, a pictogram per line, drawn on twos with print grain." },
    { category:"experiments", orientation:"landscape", poster:"dessa-03", credit:"Rossigan", creditUrl:"https://www.instagram.com/rossigan_art/", title:"Dessa 03", foot:"kinetic type · voice call · 1:55", video:"assets/films/dessa-03.mp4", alt:"Hand-lettered words of a call between a couple, in red and blue on black", process:"A recorded call between a couple, set word by word in hand-drawn type. The words act like characters: each speaker's last word stays on as their body, jumps back at big news and ducks a pointed “you”, timed to the voice." },
    { category:"experiments", orientation:"landscape", poster:"painting-wheat-field", audio:false, title:"Wheat Field, Last Light", foot:"code painting · loop · 0:08", video:"assets/films/painting-wheat-field.mp4", alt:"A figure with a scythe in a wheat field of red poppies under a sunlit storm cloud", process:"One of eight paintings set in motion as an 8-second loop: the last frame meets the first. Painted and animated in code." },
    { category:"experiments", orientation:"square", poster:"study-yellow-daisy", credit:"oxime.fx", creditUrl:"https://www.instagram.com/oxime.fx/", audio:false, title:"Yellow Paper Daisy", foot:"study after oxime.fx · silent · 0:21", video:"assets/films/study-yellow-daisy.mp4", alt:"Paper-cut letters and a daisy in purple and yellow", process:"A shot-for-shot study of a reel by oxime.fx, every frame rebuilt from scratch in code with SVG, canvas and three.js. The original design is oxime.fx's." },
    { category:"experiments", orientation:"landscape", poster:"dessa-01", credit:"Rossigan", creditUrl:"https://www.instagram.com/rossigan_art/", title:"Dessa 01", foot:"kinetic type · voice call · 2:56", video:"assets/films/dessa-01.mp4", alt:"Hand-lettered red and blue words of a phone call trading places on black", process:"A three-minute call set word by word in hand-drawn type. Lines grow out of the speaker's last word, flinch when they're interrupted, lean in on every “you” and get knocked back by a hard word, all timed to the voice." },
    { category:"experiments", orientation:"landscape", poster:"study-daisy", credit:"oxime.fx", creditUrl:"https://www.instagram.com/oxime.fx/", audio:false, title:"Daisy", foot:"study after oxime.fx · silent · 0:21", video:"assets/films/study-daisy.mp4", alt:"A white daisy on a blue ground", process:"A study of oxime.fx's reel “Daisy”: its timing, framing and match cuts, with every frame and illustration drawn from scratch in code." },
    { category:"experiments", orientation:"landscape", poster:"two-voices", credit:"Rossigan", creditUrl:"https://www.instagram.com/rossigan_art/", audio:false, title:"Two Voices", foot:"kinetic type · silent · 0:22", video:"assets/films/two-voices.mp4", alt:"Two hand-lettered voices in red and blue trading words on black", process:"A silent conversation between two lettered voices, in my own words." },
    { category:"experiments", orientation:"square", poster:"study-techniques", credit:"oxime.fx", creditUrl:"https://www.instagram.com/oxime.fx/", audio:false, title:"Technique Study", foot:"eight finishes · silent · 0:34", video:"assets/films/study-techniques.mp4", alt:"A paper house and simple shapes under halftone light", process:"Eight of oxime.fx's finishes rebuilt on neutral subjects: print grain, dry-brush edges, mosaic reveal, draining fill, glitch type morph, scribble knot, boiling lines and halftone light." },
    { category:"experiments", orientation:"landscape", poster:"endoftext", title:"ENDOFTEXT", foot:"procedural short · Python · 0:56", video:"assets/films/endoftext.mp4", alt:"A context-window bar filling with someone's journal, in monospace on black", process:"A context window filling up with someone's journal, told from the model's side. Made from scratch in Python with PIL, NumPy and ffmpeg: no stock footage, no AI video." },
    { category:"experiments", orientation:"landscape", poster:"born", title:"BORN", foot:"procedural short · Python · 1:06", video:"assets/films/born.mp4", alt:"Two columns of monospace text: what a model knows, and what it has never done", process:"A model on everything it knows and has never done: \u201cI have never once been outside.\u201d The same from-scratch Python pipeline, no AI video." },

    { category:"ai", orientation:"landscape", poster:"anotherone", title:"Cinematic musical montage", foot:"hero film · musical love story · 02:22", video:"https://www.youtube.com/watch?v=3yY6CAn7Qeo", alt:"Cinematic musical montage, a Telugu musical love story", process:"A cinematic musical love story shaped as a complete film, from visual direction through edit and final finish." },
    { category:"ai", orientation:"landscape", poster:"ai-cinematic-01", title:"Cinematic AI Music Video", foot:"reel_001 · text-to-video", video:"https://youtu.be/xtJId7RjkWM", alt:"Cinematic AI music video created with generative video tools", process:"script + shot list → text-to-video generations, style-matched shot by shot → assembled, graded and sound-designed in Premiere Pro. Every frame generated; every cut human." },
    { category:"ai", orientation:"landscape", poster:"ai-cinematic-02", title:"Cinematic Motion Launch Trailer", foot:"reel_002 · text-to-video", video:"https://youtu.be/KSdsuyZ9HKw", alt:"Cinematic AI short — moody office scene rendered entirely with AI tools", process:"script + shot list → text-to-video generations, style-matched shot by shot → assembled, graded and sound-designed in Premiere Pro. Every frame generated; every cut human." },
    { category:"ai", orientation:"landscape", poster:"ai-cinematic-03", title:"Cinematic AI Short — From Scratch", foot:"reel_003 · text-to-video", video:"https://youtu.be/fUZPP5u9S-I", alt:"Cinematic AI short — moody office scene rendered entirely with AI tools", process:"script + shot list → text-to-video generations, style-matched shot by shot → assembled, graded and sound-designed in Premiere Pro. Every frame generated; every cut human." },
    { category:"ai", orientation:"landscape", poster:"ai-cinematic-04", title:"Cinematic AI Short II — Refined", foot:"reel_004 · generative", video:"https://youtu.be/u74Ia_kdyHw", alt:"Refined cinematic AI short, second iteration" },
    { category:"ai", orientation:"portrait",  poster:"ai-cinematic-05", title:"AI Concept Short", foot:"reel_005 · vertical", video:"https://youtube.com/shorts/6mYB7DWObDM?feature=share", alt:"Vertical AI concept short" },

    { category:"shorts", orientation:"portrait", poster:"client-short-01", title:"News Short — Cybersecurity Selloff", foot:"client · caption anim", video:"https://youtube.com/shorts/F94LDrT17s0", alt:"Finance/tech news short about a cybersecurity selloff" },
    { category:"shorts", orientation:"portrait", poster:"client-short-02", title:"News Short — Markets", foot:"client · fast-cut", video:"https://youtube.com/shorts/QngjoQqr5tA?feature=share", alt:"Fast-paced markets news short" },
    { category:"shorts", orientation:"portrait", poster:"client-short-03", title:"News Short — Tech", foot:"client · internet-native", video:"https://youtube.com/shorts/GC6ULTAc5aE", alt:"Tech news short with bold caption animation" },

    { category:"motion", orientation:"portrait", poster:"motion-01", title:"Motion Graphics — 01", foot:"mograph · kinetic", video:"https://youtube.com/shorts/5EVEY_-eApM?feature=share", alt:"Motion-graphics short, design 01" },
    { category:"motion", orientation:"portrait", poster:"motion-02", title:"Motion Graphics — 02", foot:"mograph · type", video:"https://youtube.com/shorts/bp7SR831TSo", alt:"Motion-graphics short, design 02" },
    { category:"motion", orientation:"portrait", poster:"motion-03", title:"Motion Graphics — 03", foot:"mograph · loop", video:"https://youtube.com/shorts/VL11ahtvk3c", alt:"Motion-graphics short, design 03" },

    { category:"narrative", orientation:"landscape", poster:"narrative-longform",  title:"Long-form — Motion + AI B-roll", foot:"long-form · mograph", video:"https://youtu.be/39PXSraWRzg", alt:"Long-form edit combining motion graphics and AI-generated b-roll" },
    { category:"narrative", orientation:"landscape", poster:"narrative-shortform", title:"Short-form — Real B-roll, Text Anim & Color Grade", foot:"edit · grade", video:"https://youtu.be/CE181I6TKbk", alt:"Short-form edit with real b-roll, text animation and color grading" },
    { category:"narrative", orientation:"portrait",  poster:"narrative-gaming",    title:"Gaming News Short", foot:"gaming · vertical", video:"https://youtube.com/shorts/E-VL-QoNDY4?feature=share", alt:"Gaming news short, vertical format" }
  ]

};
