/**
 * media-demo.js
 *
 * The looping demo clips on Projects (.media-demo) play on their own, so
 * each one gets a Pause / Play button below it (WCAG 2.2.2). Visitors who
 * ask their device for reduced motion see the still image until they
 * press Play. The button sits outside the clip's link, so pressing it
 * never opens the app.
 */
document.addEventListener("DOMContentLoaded", function () {
    var reduce = window.matchMedia &&
        window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    document.querySelectorAll("video.media-demo").forEach(function (video) {
        var holder = video.closest(".media-demo-link") || video;
        var button = document.createElement("button");
        button.type = "button";
        button.className = "media-demo-toggle";

        function show() {
            var playing = !video.paused;
            button.innerHTML = playing
                ? '<span aria-hidden="true">\u23F8\uFE0E</span> Pause clip'
                : '<span aria-hidden="true">\u25B6\uFE0E</span> Play clip';
        }

        if (reduce) {
            video.removeAttribute("autoplay");
            video.pause();
        }

        button.addEventListener("click", function () {
            if (video.paused) {
                var started = video.play();
                if (started && started.catch) {
                    started.catch(function () {});
                }
            } else {
                video.pause();
            }
        });
        video.addEventListener("play", show);
        video.addEventListener("pause", show);

        var row = document.createElement("div");
        row.className = "media-demo-controls";
        row.appendChild(button);
        holder.insertAdjacentElement("afterend", row);
        show();
    });
});
