(() => {
  const MAX_WAIT_MS = 8000;
  const CHECK_INTERVAL_MS = 80;

  function showError(stage, message) {
    stage.replaceChildren();
    const error = document.createElement("p");
    error.className = "error-message";
    error.textContent = message;
    stage.append(error);
  }

  function waitForRuffle(startedAt) {
    if (window.RufflePlayer) {
      return Promise.resolve(window.RufflePlayer);
    }
    if (Date.now() - startedAt > MAX_WAIT_MS) {
      return Promise.reject(new Error("Ruffle could not be loaded. Please check the network connection and reload this page."));
    }
    return new Promise((resolve, reject) => {
      window.setTimeout(() => {
        waitForRuffle(startedAt).then(resolve).catch(reject);
      }, CHECK_INTERVAL_MS);
    });
  }

  function sizePlayer(player) {
    player.style.width = "min(100%, 980px)";
    player.style.height = "min(75vh, 735px)";
  }

  async function createPlayer(stage, swfPath) {
    try {
      const RufflePlayer = await waitForRuffle(Date.now());
      const ruffle = RufflePlayer.newest();
      const player = ruffle.createPlayer();
      sizePlayer(player);
      stage.replaceChildren();
      stage.append(player);
      await player.load(swfPath);
    } catch (error) {
      const message = error && error.message ? error.message : String(error);
      showError(stage, `This preserved Flash lesson could not be opened with Ruffle. ${message}`);
    }
  }

  function boot() {
    const stage = document.getElementById("ruffle-stage");
    if (!stage) {
      return;
    }
    const swfPath = stage.dataset.swf;
    if (!swfPath) {
      showError(stage, "This lesson page is missing its SWF file path.");
      return;
    }
    createPlayer(stage, swfPath);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot, { once: true });
  } else {
    boot();
  }
})();
