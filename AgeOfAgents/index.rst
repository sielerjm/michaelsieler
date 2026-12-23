.. _ageofagents-top:


Age of Agents
=============

Age of Agents is a game I am building that draws research work as a living town. The town below is my CV: each street is a section, and each building is a job, degree, paper or project.

.. raw:: html

   <div class="aoa-town swiper mySwiper">
       <div class="swiper-wrapper">
       <div class="swiper-slide aoa-slide">
           <a class="aoa-picture" href="demo/" data-place="town-hall" tabindex="-1">
               <picture>
                   <source media="(max-width: 600px)" srcset="../_static/ageofagents/town-hall-phone.webp">
                   <img src="../_static/ageofagents/town-hall.webp" alt="The town square: a grey-roofed stone town hall with a clock tower stands beside the road from the dock. Across the road are a small records house, a round fountain and a notice board, and a figure labeled Michael stands between them.">
               </picture>
           </a>
           <div class="aoa-strip">
               <p><strong>Town hall</strong>: who I am and what I study</p>
               <a class="aoa-enter" href="demo/" data-place="town-hall"><span class="aoa-label">Walk in here</span><span class="visually-hidden">: Town hall</span></a>
           </div>
       </div>
       <div class="swiper-slide aoa-slide">
           <a class="aoa-picture" href="demo/" data-place="research" tabindex="-1">
               <picture>
                   <source media="(max-width: 600px)" srcset="../_static/ageofagents/research-phone.webp">
                   <img src="../_static/ageofagents/research.webp" alt="A street named Research Appointments, lined with green-roofed houses. Each is labeled with a lab or program and its years, and the newest, the Liberti Lab, has a brown roof and a chimney.">
               </picture>
           </a>
           <div class="aoa-strip">
               <p><strong>Research appointments</strong>: where I have worked, from undergrad to the Liberti Lab</p>
               <a class="aoa-enter" href="demo/" data-place="research"><span class="aoa-label">Walk in here</span><span class="visually-hidden">: Research appointments</span></a>
           </div>
       </div>
       <div class="swiper-slide aoa-slide">
           <a class="aoa-picture" href="demo/" data-place="publications" tabindex="-1">
               <picture>
                   <source media="(max-width: 600px)" srcset="../_static/ageofagents/publications-phone.webp">
                   <img src="../_static/ageofagents/publications.webp" alt="A street named Publications. White stone monuments labeled with a year and first author line one side of the road; fenced, empty plots marked In prep and two pale preprint houses line the other.">
               </picture>
           </a>
           <div class="aoa-strip">
               <p><strong>Publications</strong>: a monument for each paper, a fenced plot for each one in preparation</p>
               <a class="aoa-enter" href="demo/" data-place="publications"><span class="aoa-label">Walk in here</span><span class="visually-hidden">: Publications</span></a>
           </div>
       </div>
       <div class="swiper-slide aoa-slide">
           <a class="aoa-picture" href="demo/" data-place="creative-quarter" tabindex="-1">
               <picture>
                   <source media="(max-width: 600px)" srcset="../_static/ageofagents/creative-quarter-phone.webp">
                   <img src="../_static/ageofagents/creative-quarter.webp" alt="A green lot with a dashed border named Creative Quarter, Projects. It holds a small landmark for each project: a model town, an arcade cabinet, an observatory, a transit board, a kiln, a pond with a fish and a sticker shop.">
               </picture>
           </a>
           <div class="aoa-strip">
               <p><strong>Creative Quarter</strong>: games, apps, ceramics and stickers</p>
               <a class="aoa-enter" href="demo/" data-place="creative-quarter"><span class="aoa-label">Walk in here</span><span class="visually-hidden">: Creative Quarter</span></a>
           </div>
       </div>
       </div>
       <div class="swiper-button-next"></div>
       <div class="swiper-button-prev"></div>
       <div class="aoa-foot">
           <div class="swiper-pagination"></div>
           <p class="aoa-closed-note"><span class="aoa-for-mouse">Opens here in the page (about 9 MB).</span><span class="aoa-for-touch">Opens over the whole screen (about 9 MB).</span></p>
           <p class="aoa-open-note" hidden>Drag to move. Pinch, or hold Ctrl and scroll, to zoom. <button type="button" class="aoa-fill media-demo-toggle">Fill the window</button></p>
           <p class="aoa-problem" role="status"></p>
       </div>
   </div>

How the game works
------------------

The town above is built from my CV. The full game builds one from each research project's real files, commits and dates:

- **Plans are districts**, and each step of a plan is a building going up.
- **Files are buildings and goods**: results, pipelines and data each have their own kind of building.
- **AI agents at work are the townspeople**, so you can watch who is building what.
- **Decay is the only opponent**: stale outputs and unanswered questions slowly wear the town down.

I use it to keep track of my research projects and the AI agents that help with them, and to see at a glance what is finished, what is under construction and what needs attention. The game is in an early, pre-release stage.

Tools used:

- Python (reading project files and building the town)
- JavaScript, Phaser and Vite (the map in the browser)
- Claude Code (the AI agents the town keeps track of)

------

Return to `top <ageofagents-top_>`_.

.. raw:: html

   <hr class="docutils" />
