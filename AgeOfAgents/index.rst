.. _ageofagents-top:


Age of Agents
=============

.. raw:: html

   <div class="swiper mySwiper">
       <div class="swiper-wrapper">
       <div class="swiper-slide">
           <a href="../_static/ageofagents/01-city-overview-2400.webp"><img src="../_static/ageofagents/01-city-overview-1600.webp" alt="Isometric view of a small green town. A main road runs from the town hall across the map, and side roads lead into hedged blocks labeled Design, Data, Analysis and Manuscript. Finished houses have blue or brown roofs, some are under construction, and ghostly outlines show planned work."></a>
           <p class="swiper-caption">A whole project seen as a town, with one road for each phase of the work.</p>
       </div>
       <div class="swiper-slide">
           <a href="../_static/ageofagents/02-dock-and-town-square-2400.webp"><img src="../_static/ageofagents/02-dock-and-town-square-1600.webp" alt="Two wooden sailing ships loaded with crates are moored at a dock on a blue lake. A road leads past a row of grey civic houses to a paved town square with a fountain, a tall stone town hall, a chronicle hall and a registry office. Small figures holding signs line up at the square, and porters walk along the road."></a>
           <p class="swiper-caption">Data arrives by ship at the dock, and the town square is where questions wait.</p>
       </div>
       <div class="swiper-slide">
           <a href="../_static/ageofagents/03-district-at-work-2400.webp"><img src="../_static/ageofagents/03-district-at-work-1600.webp" alt="A fenced, isometric block of land beside a road. Small characters work among the buildings: one stands on a building site with scaffolding and a question mark above them, another inspects a timber house with a cracked wall. A flag marks a new plot, fog covers one building, and moss grows on another."></a>
           <p class="swiper-caption">Agents at work in one district: a builder on scaffolding, an inspector checking walls.</p>
       </div>
       <div class="swiper-slide">
           <a href="../_static/ageofagents/04-residents-and-homes-2400.webp"><img src="../_static/ageofagents/04-residents-and-homes-1600.webp" alt="A grid of fifteen cards, each showing a small house and its resident: Governor, Scout, Builder, Tester, Scribe, Painter, Sculptor, Farmer, Stacker, Inspector, Counsel, Priest, Surveyor, Sorter and Porter. Each card names the home and two idle pastimes, such as reading on the steps or fishing off the pier."></a>
           <p class="swiper-caption">Every kind of agent has a home and something to do between jobs.</p>
       </div>
       <div class="swiper-slide">
           <a href="../_static/ageofagents/05-town-hall-2400.webp"><img src="../_static/ageofagents/05-town-hall-1600.webp" alt="An isometric cream stone town hall with slate roofs, a central clock tower topped by a gold flag, corner turrets and rows of pointed arched windows, standing on a pale sand plaza."></a>
           <p class="swiper-caption">The town hall, where the chief of staff briefs you each morning.</p>
       </div>
       </div>
       <div class="swiper-pagination"></div>
       <div class="swiper-button-next"></div>
       <div class="swiper-button-prev"></div>
   </div>

Concept art from the game. Click an image to enlarge it.

Age of Agents is a game I am building that draws research work as a living town, seen from above like a city in a strategy game. Each project becomes a town built from its real files, commits and dates:

- **Plans are districts**, and each step of a plan is a building going up.
- **Files are buildings and goods**: results, pipelines and data each have their own kind of building.
- **AI agents at work are the townspeople**, so you can watch who is building what.
- **Decay is the only opponent**: stale outputs and unanswered questions slowly wear the town down.

I use it to keep track of my research projects and the AI agents that help with them, and to see at a glance what is finished, what is under construction and what needs attention.

The game is in an early, pre-release stage.

Demo
----

`Open the demo <demo/>`_ to walk through my CV as a town. Each part of the CV is a street, and each job, degree, paper and award is a building or a landmark. Click one to read about it and follow its link to the real page on this site. My projects are in the Creative Quarter. The demo is a read-only snapshot, so nothing you click changes anything.

.. figure:: ../Media/images/AgeOfAgents__demo.png
   :alt: Isometric map of the demo town. A road runs from a dock and a stone town hall past streets labeled Education, Research Appointments, Publications, Teaching and Mentorship, Skills and Service to a green Creative Quarter of projects.
   :align: center
   :width: 90%
   :target: demo/

   Click the picture to open the demo (about 9 MB).

Tools used:

- Python (reading project files and building the town)
- JavaScript, Phaser and Vite (the map in the browser)
- Claude Code (the AI agents the town keeps track of)

------

Return to `top <ageofagents-top_>`_.

.. raw:: html

   <hr class="docutils" />
