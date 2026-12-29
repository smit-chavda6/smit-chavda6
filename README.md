<p><img src="assets/banner.svg" width="100%" alt="Smit Chavda"></p>

I'm an AI engineer from Bhavnagar, Gujarat. I build LLM infrastructure and the apps around it: a gateway that keeps working when a provider goes down, a photo sorter that runs entirely on your own computer, and the billing app a stitching shop runs on.

I finished my B.Tech in Computer Engineering in 2026 (CGPA 9.06) and spent March to August as an AI engineer intern at Dehix. I'm open to AI engineering roles.

**[Portfolio](https://smitchavda.vercel.app)** &nbsp;&nbsp; **[LinkedIn](https://www.linkedin.com/in/smit-chavda6/)** &nbsp;&nbsp; **[smitchavda6756@gmail.com](mailto:smitchavda6756@gmail.com)**

<br>

### Tessaroute

One OpenAI-compatible API in front of OpenAI, Anthropic, Gemini and Azure. When a provider fails, the request retries, then moves to the next one, and a circuit breaker keeps traffic away until it recovers. Repeated questions come from a cache that matches on meaning as well as exact text. Every call is logged with its cost and latency.

Python, FastAPI, PostgreSQL with pgvector, Redis, React. [Site](https://tessaroute.vercel.app) and [code](https://github.com/smit-chavda6/Tessaroute).

<a href="https://tessaroute.vercel.app"><img src="assets/tessaroute.webp" width="100%" alt="Tessaroute dashboard showing request volume, cost, success rate and latency for the last 24 hours"></a>

<br>

### LocalSort

A free desktop app that sorts your photos into folders without uploading any of them. The model runs on your CPU, and the app blocks its own network access while it works. You can search by describing a photo in English, Hindi or Gujarati.

I tested it on 646 photos it hadn't been tuned on: 78% went to the right subfolder, 15% to a wrong one, and 7% it left for you to decide.

Python, ONNX Runtime, SigLIP, Svelte. [Download for Windows or Linux](https://localsort.vercel.app) and [code](https://github.com/smit-chavda6/localsort).

<a href="https://localsort.vercel.app"><img src="assets/localsort.webp" width="100%" alt="LocalSort home screen: 209 photos sorted into 16 folders such as Nature, Animals and Art"></a>

<br>

### GlassHome TV

An Android TV home screen without the ads. It's light enough for a 1 GB TV, and its clock can sit behind the mountains in your wallpaper. It builds on [glassOS-tv](https://github.com/jmarknavarro/glassOS-tv) by jmarknavarro; I added the depth wallpapers, a music mode with synced lyrics, and the capsule dock. [Code](https://github.com/smit-chavda6/glasshome-tv).

<a href="https://github.com/smit-chavda6/glasshome-tv"><img src="assets/glasshome.webp" width="100%" alt="GlassHome TV home screen: a large clock partly hidden by misty hills, above a dock of app icons"></a>

<br>

### More things I've built

**[Uma Maheshwar](https://uma-maheshwar.vercel.app)** replaced the paper khata at a buttonhole and button job-work shop. Bills go to customers on WhatsApp as PDFs, and the owner and staff share one ledger that works offline, in Gujarati and English. React Native, SQLite, Firebase.

**[ContextOS](https://github.com/smit-chavda6/ContextOS-extension)** is a Chrome extension that saves the goals, decisions and code from a Claude, ChatGPT, Gemini or DeepSeek chat and carries them into your next one. [Site](https://context-os-extension.vercel.app).

**[CineSphere](https://github.com/smit-chavda6/CineSphere)** recommends films with a scoring engine I wrote myself. Its group mode weighs the least happy person as heavily as the average, so one person's favourite can't win if someone else would hate it. Next.js, TypeScript. [Site](https://cinesphere-sage-one.vercel.app).

**[Home Decor](https://github.com/smit-chavda6/HOME-DECOUR-FURNITURE)** is a furniture shop where you can place a sofa in your room with AR, or upload a photo of the room and ask Gemini what would suit it. Next.js, MongoDB, Three.js. [Site](https://homedecorfurnitureshop.vercel.app).

**[JobPilot AI](https://github.com/smit-chavda6/jobpilot-ai)** drafts resumes and cover letters in which every claim points back to a fact you've confirmed. You review and submit each application yourself. FastAPI, React, PostgreSQL.

**[ManProTech](https://manprotech.in)** is a company website with its own CMS. React, PHP, MySQL.

<br>

### What I work with

Mostly Python and TypeScript. FastAPI and Node on the server, React, Next.js and Svelte in front, PostgreSQL, Redis, MongoDB and SQLite for data. Docker, GitHub Actions and Azure to ship it. I also write Java, C and C++.

<br>

<p><sub>The banner is modelled on a chopda, the red cloth account book that Gujarati shops keep their khata in. The rows of stitching are <a href="assets/banner.py">computed from the letters</a>.</sub></p>

<p><sub>The Tessaroute screenshot shows demo data. Photos in the LocalSort screenshot are from <a href="https://google.github.io/docci/">DOCCI</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, cropped.</sub></p>
