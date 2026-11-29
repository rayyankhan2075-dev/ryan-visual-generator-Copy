
const WEBSITE_ORIGIN =
  "https://ryan-visual-generator-copy-d7xqk3gdcvryzjybghcvkc.streamlit.app";

chrome.runtime.onInstalled.addListener(() => {
  console.log("RYAN FLOW AUTOMATOR background ready.");
});

chrome.runtime.onMessageExternal.addListener(
  (message, sender, sendResponse) => {
    const senderUrl = sender.url || "";

    if (!senderUrl.startsWith(WEBSITE_ORIGIN + "/") &&
        senderUrl !== WEBSITE_ORIGIN) {
      sendResponse({
        success: false,
        message: "Website not authorized."
      });
      return;
    }

    if (message.type === "RYAN_QUEUE_STATUS") {
      chrome.storage.local.get(
        ["ryan_queue", "ryan_queue_status"],
        (data) => {
          sendResponse({
            success: true,
            queue: data.ryan_queue || null,
            status: data.ryan_queue_status || "idle"
          });
        }
      );

      return true;
    }

    if (message.type === "RYAN_QUEUE_START") {
      if (!message.queue ||
          !Array.isArray(message.queue.prompts) ||
          message.queue.prompts.length === 0) {
        sendResponse({
          success: false,
          message: "Queue is empty or invalid."
        });
        return;
      }

      chrome.storage.local.set(
        {
          ryan_queue: message.queue,
          ryan_queue_status: "queued",
          ryan_queue_started_at: Date.now()
        },
        () => {
          sendResponse({
            success: true,
            message: "Queue received and saved.",
            total: message.queue.prompts.length
          });
        }
      );

      return true;
    }

    sendResponse({
      success: false,
      message: "Unknown message type."
    });
  }
);
