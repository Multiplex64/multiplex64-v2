{
  filter = document.getElementById("select-filter");
  if (filter) {
    filter.addEventListener("change", function () {
      if (this.value) {
        window.location.href = this.value;
      }
    });
  }
}
