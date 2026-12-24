/* 
Main script
Runs in a limited scope on full page load, 
to avoid polluting global namespace
*/
{
  let pageRequestController = null;
  let pageRequestId = 0;

  // Stuff that runs when the document fully loads
  const leftbarToggle = document.querySelectorAll("._leftbar-toggle");
  for (var i = 0; i < leftbarToggle.length; i++) {
    const toggleButton = leftbarToggle[i];
    toggleButton.addEventListener("click", function () {
      if (document.body.classList.contains("_leftbar-open")) {
        document.body.classList.remove("_leftbar-open");
      } else {
        document.body.classList.add("_leftbar-open");
      }
    });
  }

  // Get page content as json
  async function getPageContent(url, signal) {
    fetchUrl = new URL(url, window.location.href);
    fetchUrl.searchParams.set("t", "ppr");
    const response = await fetch(fetchUrl, {
      method: "GET",
      headers: {
        "X-Partial-Request": "true",
      },
      signal,
    });
    if (!response.ok) {
      throw new Error(`Page request failed with status ${response.status}`);
    }
    const data = await response.json();
    return data;
  }

  async function setPageContent(content, requestId = null) {
    if (requestId !== null && requestId !== pageRequestId) return false;
    document.querySelector("main").innerHTML = content.content;
    title = content.title || "Multiplex64 Page";
    document.title = title;
    document
      .querySelector('meta[property="og:title"]')
      .setAttribute("content", title);
    description = content.description || "Multiplex64 Page";
    document
      .querySelector('meta[name="description"]')
      .setAttribute("content", description);
    document
      .querySelector('meta[property="og:description"]')
      .setAttribute("content", description);
    if (content.script) {
      const scriptArea = document.querySelector("#_scripts");
      scriptArea.innerHTML = content.script;
      const scripts = Array.from(scriptArea.querySelectorAll("script"));

      for (const oldScriptEl of scripts) {
        if (requestId !== null && requestId !== pageRequestId) return false;
        const newScriptEl = document.createElement("script");

        // Copy all attributes (src, type, integrity, crossorigin, etc.)
        Array.from(oldScriptEl.attributes).forEach((attr) => {
          newScriptEl.setAttribute(attr.name, attr.value);
        });

        if (oldScriptEl.src) {
          // External script: force sequential order and wait for it to load
          newScriptEl.async = false;
          const loadPromise = new Promise((resolve, reject) => {
            newScriptEl.onload = resolve;
            newScriptEl.onerror = reject;
          });
          oldScriptEl.parentNode.replaceChild(newScriptEl, oldScriptEl);
          await loadPromise;
          if (requestId !== null && requestId !== pageRequestId) return false;
        } else {
          // Inline script: only append text when there is no src
          newScriptEl.textContent = oldScriptEl.textContent;
          oldScriptEl.parentNode.replaceChild(newScriptEl, oldScriptEl);
        }
      }
    }
    load();
    return true;
  }

  // Navigate to a page without full reload
  window._goto = async function (loc, history = true) {
    if (/^(?:[a-z]+:)|^(\/alt)/.test(loc)) {
      /*
      Confirm box disabled
      userConfirm = confirm("You are leaving Multiplex64. Are you sure you want to proceed?");
      if (userConfirm) {
        window.location.href = loc
      }
      */
      window.location.href = loc;
    } else {
      const requestId = ++pageRequestId;
      if (pageRequestController) {
        pageRequestController.abort();
      }
      pageRequestController = new AbortController();

      // Try to load page
      try {
        const data = await getPageContent(loc, pageRequestController.signal);
        if (requestId !== pageRequestId) return;
        const applied = await setPageContent(data, requestId);
        if (!applied) return;
      } catch (error) {
        if (requestId !== pageRequestId || error.name === "AbortError") return;
        msg = "Check your internet connection.";
        if (!navigator.onLine) {
          msg =
            "Your browser is offline. Connect to the internet and try again.";
        }
        await setPageContent(
          {
            content: `
<div class="_standard">
<h1>Uh Oh!</h1>
<p>
We couldn't connect you to our server. ${msg}
</p>
</div>`,
          },
          requestId,
        );
      }

      if (
        window.location.href !== new URL(loc, window.location.href).href &&
        history == true
      ) {
        window.history.pushState({}, "", loc);
      }
    }
  };

  // Script to be run every time new page is navigated to
  function load() {
    // Override anchors
    anchors = document.querySelectorAll("a");
    for (var i = 0; i < anchors.length; i++) {
      anchor = anchors[i];
      if (!anchor.classList.contains("_normal")) {
        anchor.classList.add("_normal");
        if (!/^(#|javascript:)/.test(anchor.getAttribute("href"))) {
          anchor.addEventListener(
            "click",
            function (e) {
              _goto(this.getAttribute("href"));
              e.preventDefault();
            },
            false,
          );
        }
      }
    }
  }

  // Run load script on first page load
  window.addEventListener("popstate", function () {
    _goto(window.location.pathname, false);
  });
  load();
}
