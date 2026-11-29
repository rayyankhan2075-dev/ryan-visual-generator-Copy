
(() => {
  if (window.__RYAN_WEBSITE_BRIDGE__) return;
  window.__RYAN_WEBSITE_BRIDGE__ = true;

  window.addEventListener("message", (event) => {
    const message = event.data;

    if (
      !message ||
      message.type !== "RYAN_WEBSITE_QUEUE_START"
    ) {
      return;
    }

    if (
      !message.queue ||
      !Array.isArray(message.queue.prompts) ||
      message.queue.prompts.length === 0
    ) {
      event.source?.postMessage({
        type: "RYAN_WEBSITE_QUEUE_RESULT",
        success: false,
        message: "Queue is empty or invalid."
      }, event.origin);

      return;
    }

    chrome.runtime.sendMessage({
      type: "RYAN_QUEUE_START",
      queue: message.queue
    }, (response) => {
      const error = chrome.runtime.lastError;

      event.source?.postMessage({
        type: "RYAN_WEBSITE_QUEUE_RESULT",
        success: !error && !!response?.success,
        message: error
          ? error.message
          : response?.message || "Queue transfer failed.",
        total: response?.total || 0
      }, event.origin);
    });
  });

  console.log("RYAN WEBSITE BRIDGE READY");
})();
