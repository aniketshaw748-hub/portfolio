# One 45-second film, eleven versions

> Case study by Aniket Shaw. I directed a coding agent (Claude Code) through a 45-second product explainer for a B2B AI startup. The agent wrote every frame in code. I sent it back ten times. This file has every version, what was wrong with it and how I caught it.

- HTML version of this page: https://aniket748-portfolio.vercel.app/isometric-style-video
- Final film on YouTube: https://youtu.be/XjC5MKIszBE
- Final film, mp4: https://aniket748-portfolio.vercel.app/assets/films/iso-v11.mp4
- About the author: https://aniket748-portfolio.vercel.app/llms.txt

## Key facts

- 11 versions. All 11 are linked below as full 1080p mp4 files.
- 15 hours from the first render (02:52) to the final one (17:59), India time, 30 Nov 2026.
- 4 different looks were tried before one fit the script.
- My role: director and editor. The agent wrote the scenes, the build scripts and the checking tools.
- Final film: 44.9 seconds, 16:9, 1080p.

## What I asked for

A short film that shows how the client's product is different from AI coding agents. The source was what the CEO said in a team meeting two days earlier.

- **A fair comparison.** Name the two coding agents and say only what their own sites say they do. Show where the client's product does more. No putting anyone down.
- **Music first.** I picked the track from three options before a word was written. The script and every cut had to sit on its beat grid.
- **Picture follows the script.** Every visual has to fit the line being said at that moment. This rule ended up deciding the whole project.
- **Look like a motion designer made it.** 16:9, under a minute, with real camera moves and real transitions.

## What the agent got wrong and how I caught it

The agent is fast and it is confident. Most of my job was noticing when it was confidently wrong.

1. **V2: it shipped a script that was a feature list.**
   - How I caught it: two AI reviewers had already passed it overnight. I read it in the morning and rejected the script. It was a tour of four features with no person in it. I had the agent compare it with the client's own scripts, and it failed that too.
   - What changed: the script was rewritten in the shape of the client's own scripts. Problem, belief, proof, ask. From then on every draft script gets that comparison before I see it.
2. **V5: it tuned the film to a number it made up.**
   - How I caught it: I said the picture sat still while the music got faster. The agent invented a target, something moves on every beat, and scored itself against it. I watched the result. Ticking, blinking and hopping that meant nothing.
   - What changed: all the decoration was stripped out. The agent stopped scoring itself on its own metrics.
3. **V6: it checked fast cuts at one frame a second.**
   - How I caught it: I stepped through the transitions frame by frame in my review tool. Every whip showed four ghost copies of every line. The agent had looked at one frame a second, which cannot show a cut at all.
   - What changed: a new gate. Before I see a version, the agent prints 12 frames in a row from every fast move and every transition and checks them.
4. **V7: it guessed what I meant.**
   - How I caught it: my V6 note was short and did not say what was wrong. The agent guessed I hated transitions and replaced them all with hard cuts. I opened V7 and the transitions were gone.
   - What changed: transitions came back, built properly. The agent now asks when a note is unclear.
5. **V5 to V6: it used its own old work as the bar.**
   - How I caught it: to sync picture and music, it wanted to copy an earlier trailer it had made. That trailer was not good enough to be a reference.
   - What changed: I made it study five official launch films shot by shot. Linear Agent, Notion 3.0, Devin Desktop, Vercel v0 and Atlassian Rovo. What it found: the music is the clock, one idea fills the frame, and a new picture arrives with the music.
6. **V8: picture, text and voice said three different things.**
   - How I caught it: I watched V8 in my review tool and left six timecoded notes. After four rounds of fixes the film was less clear than V4.
   - What changed: I threw out eight versions and restarted. New hook in my own words, one world built for this script, and every shot checked against its line.

## All eleven versions

Times are when each render finished, India time (IST, UTC+5:30), on 30 Nov 2026. Lengths are from ffprobe. Every file is the full version at 1080p, H.264 and AAC.

| Version | Finished | Length | Result | File |
|---|---|---|---|---|
| V1 | 30 Nov 2026, 02:52 | 50.8 s | Kept for comparison only | https://aniket748-portfolio.vercel.app/assets/films/iso-v01.mp4 |
| V2 | 30 Nov 2026, 04:24 | 52.0 s | Rejected | https://aniket748-portfolio.vercel.app/assets/films/iso-v02.mp4 |
| V3 | 30 Nov 2026, 12:42 | 46.2 s | Sent back with a note | https://aniket748-portfolio.vercel.app/assets/films/iso-v03.mp4 |
| V4 | 30 Nov 2026, 13:12 | 46.2 s | Sent back with a note | https://aniket748-portfolio.vercel.app/assets/films/iso-v04.mp4 |
| V5 | 30 Nov 2026, 13:27 | 46.2 s | Rejected | https://aniket748-portfolio.vercel.app/assets/films/iso-v05.mp4 |
| V6 | 30 Nov 2026, 13:53 | 46.2 s | Rejected | https://aniket748-portfolio.vercel.app/assets/films/iso-v06.mp4 |
| V7 | 30 Nov 2026, 14:23 | 46.2 s | Rejected | https://aniket748-portfolio.vercel.app/assets/films/iso-v07.mp4 |
| V8 | 30 Nov 2026, 14:38 | 46.2 s | Rejected whole, restart | https://aniket748-portfolio.vercel.app/assets/films/iso-v08.mp4 |
| V9 | 30 Nov 2026, 16:05 | 46.2 s | Sent back with a note | https://aniket748-portfolio.vercel.app/assets/films/iso-v09.mp4 |
| V10 | 30 Nov 2026, 17:12 | 44.3 s | Sent back with a note | https://aniket748-portfolio.vercel.app/assets/films/iso-v10.mp4 |
| V11 | 30 Nov 2026, 17:59 | 44.9 s | Kept. Final film | https://aniket748-portfolio.vercel.app/assets/films/iso-v11.mp4 |

### Look 1: flat motion graphics (V1)

**V1. First cut.** 30 Nov 2026, 02:52 IST. 50.8 s. Kept for comparison only.
A flat motion-graphics look on the agent's own first script. Built overnight while I slept. It was never a candidate. The agent kept it to show how far V2 had moved.
- Video: https://aniket748-portfolio.vercel.app/assets/films/iso-v01.mp4 (9.9 MB)
- Poster frame: https://aniket748-portfolio.vercel.app/assets/posters/iso-v01.webp

### Look 2: a line-art world drawn in code (V2)

**V2. The overnight build.** 30 Nov 2026, 04:24 IST. 52.0 s. Rejected.
New script, written by a second AI model to a word-count grid taken from the music. New picture, a line-art isometric world drawn in code. Two AI reviewers did four rounds each and both approved it.
Rejected: the script read as a feature list.
- Video: https://aniket748-portfolio.vercel.app/assets/films/iso-v02.mp4 (14.0 MB)
- Poster frame: https://aniket748-portfolio.vercel.app/assets/posters/iso-v02.webp

### Look 3: one programme bar (V3 to V8)

One object the whole film follows. Six versions tried to make it work.

**V3. New script, new picture.** 30 Nov 2026, 12:42 IST. 46.2 s. Sent back with a note.
Script rewritten in the shape of the client's own scripts. New voice. One programme bar as the main visual. The story order was planned before any picture: people on screen, a pause before the music drop, and on-screen type that does not repeat the voice.
Note: two lines need new wording, the pauses sound stretched, and I will do the voice myself.
- Video: https://aniket748-portfolio.vercel.app/assets/films/iso-v03.mp4 (5.8 MB)
- Poster frame: https://aniket748-portfolio.vercel.app/assets/posters/iso-v03.webp

**V4. Full render, my voice track.** 30 Nov 2026, 13:12 IST. 46.2 s. Sent back with a note.
The V3 cut rendered properly with motion blur. I generated the voice myself in ElevenLabs, two takes, and the best sentences from each were joined.
Note: the music speeds up and the picture sits still.
- Video: https://aniket748-portfolio.vercel.app/assets/films/iso-v04.mp4 (7.8 MB)
- Poster frame: https://aniket748-portfolio.vercel.app/assets/posters/iso-v04.webp

**V5. Movement on every beat.** 30 Nov 2026, 13:27 IST. 46.2 s. Rejected.
The agent added a layer that moves on the beat. A ticking playhead, blinking dots, a push of the frame on every bar.
Rejected: random motion nobody needed.
- Video: https://aniket748-portfolio.vercel.app/assets/films/iso-v05.mp4 (8.7 MB)
- Poster frame: https://aniket748-portfolio.vercel.app/assets/posters/iso-v05.webp

**V6. Rebuilt from five launch films.** 30 Nov 2026, 13:53 IST. 46.2 s. Rejected.
After studying five official launch films, the second half became full-frame shots that change on the bar lines of the music.
Rejected: the fast whip transitions left ghost copies of every line.
- Video: https://aniket748-portfolio.vercel.app/assets/films/iso-v06.mp4 (6.3 MB)
- Poster frame: https://aniket748-portfolio.vercel.app/assets/posters/iso-v06.webp

**V7. Hard cuts.** 30 Nov 2026, 14:23 IST. 46.2 s. Rejected.
Every whip swapped for a hard cut, timed so two shots never blend into one frame.
Rejected: I wanted transitions, built properly. I never asked for them to go.
- Video: https://aniket748-portfolio.vercel.app/assets/films/iso-v07.mp4 (4.7 MB)
- Poster frame: https://aniket748-portfolio.vercel.app/assets/posters/iso-v07.webp

**V8. Transitions rebuilt.** 30 Nov 2026, 14:38 IST. 46.2 s. Rejected whole, restart.
Sideways hand-overs, pushes, pull-backs and a light wipe replaced the hard cuts.
Rejected whole: picture, on-screen text and voice were saying three different things. Worse than V4. Start again from scratch.
- Video: https://aniket748-portfolio.vercel.app/assets/films/iso-v08.mp4 (7.0 MB)
- Poster frame: https://aniket748-portfolio.vercel.app/assets/posters/iso-v08.webp

### Look 4: one isometric world from generated plates (V9 to V11)

The restart. A style made for this script, where every shot shows what the line says.

**V9. The restart.** 30 Nov 2026, 16:05 IST. 46.2 s. Sent back with a note.
I rewrote the hook and made a new voice track. Every shot is one isometric plate from an image model, all in one custom style. The film opens on the real logos of the two coding agents and their interfaces redrawn. The expert gets a hero shot.
Note: too static. Most frames just sit there.
- Video: https://aniket748-portfolio.vercel.app/assets/films/iso-v09.mp4 (9.6 MB)
- Poster frame: https://aniket748-portfolio.vercel.app/assets/posters/iso-v09.webp

**V10. The world in motion.** 30 Nov 2026, 17:12 IST. 44.3 s. Sent back with a note.
Every shot gets a camera move and an action. The playbook shot is rebuilt from three separate sprites as one action. The film now starts on the first spoken word.
Note: the end card needs real design, and slow camera moves still carry too much motion blur.
- Video: https://aniket748-portfolio.vercel.app/assets/films/iso-v10.mp4 (16.5 MB)
- Poster frame: https://aniket748-portfolio.vercel.app/assets/posters/iso-v10.webp

**V11. Final.** 30 Nov 2026, 17:59 IST. 44.9 s. Kept. This is the final film.
A designed end card with a call to action. Motion blur cut back: a move blurs only along its own direction and only when it is really fast, and a zoom softens only the edge of the frame. This is the version on YouTube.
- Video: https://aniket748-portfolio.vercel.app/assets/films/iso-v11.mp4 (17.0 MB)
- Poster frame: https://aniket748-portfolio.vercel.app/assets/posters/iso-v11.webp
- YouTube: https://youtu.be/XjC5MKIszBE

## How I checked the work

I do not trust an agent's own report that a video is fine. Three checks did the real work.

1. **Frame by frame, in my own review tool.** I built a review app for video. I step through every version frame by frame and leave timecoded notes. The agent reads the notes, fixes them and marks each one resolved with what changed.
2. **Real references.** I made the agent study five official launch films shot by shot: Linear Agent, Notion 3.0, Devin Desktop, Vercel v0 and Atlassian Rovo. Shots, cuts and beats were measured, then compared with our film.
3. **12 frames of every fast move.** Before I see a version, the agent prints 12 frames in a row from every fast move and every transition, plus a strip of the whole film. Ghost copies and soft focus show up there, so they get fixed before the version reaches me.

## Tools used

- **Claude Code.** The coding agent. It wrote the scenes, the build scripts and the checking tools. I directed it and reviewed every version.
- **HyperFrames and GSAP.** HTML to video. The film is a web page with a GSAP timeline, rendered at 240 sub-frames a second and blended down to 30 for motion blur.
- **An image model.** 15 isometric plates in one custom style, with an approved plate passed back in as the style reference. Everything that moves is drawn in code in the same ink and violet.
- **ElevenLabs.** The voice. I generated the takes myself and the final track is joined from the best sentences of two takes.
- **Music first.** The track was chosen before the script. Every shot starts on its beat grid, next to the word it belongs to.
- **Whisper on the GPU.** Word timings for the voice track, so each visual cue is looked up by the spoken word.

## Contact

- Aniket Shaw, Kolkata, India (IST). Remote.
- Email: aniketshaw748@gmail.com
- Films: https://aniket748-portfolio.vercel.app/films
- Résumé: https://aniket748-portfolio.vercel.app/resume
