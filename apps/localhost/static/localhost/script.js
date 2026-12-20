{
  document
    .getElementById("select-filter")
    .addEventListener("change", function () {
      if (this.value) {
        window.location.href = this.value;
      }
    });
}
