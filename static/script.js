/* 
Main script
Runs in a limited scope on full page load, 
to avoid polluting global namespace
*/
{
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
  async function getPageContent(url) {
    fetchUrl = new URL(url, window.location.href)
    fetchUrl.searchParams.set('t', 'ppr');
    const response = await fetch(fetchUrl, {
      method: "GET",
      headers: {
        "X-Partial-Request": "true",
      },
    });
    const data = await response.json();
    return data
  }
  // Script to be run every time new page is navigated to
  function load() {}
  // Navigate to a page without full reload
  window._goto = async function (loc, history = true) {
    data = await getPageContent(loc)
  };
  // Run load script on first page load
  load();
  window.test = getPageContent
}
