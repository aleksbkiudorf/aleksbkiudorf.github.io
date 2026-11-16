const moreButton = document.querySelector(".more-toggle");
const moreProjects = document.querySelector("#more-projects");

if (moreButton && moreProjects) {
  moreButton.addEventListener("click", () => {
    const expanded = moreButton.getAttribute("aria-expanded") === "true";
    moreButton.setAttribute("aria-expanded", String(!expanded));
    moreProjects.hidden = expanded;
  });
}
