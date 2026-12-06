// Build the mailto link at runtime so the address never appears in the served HTML.
function revealEmails() {
  document.querySelectorAll("a.obfuscated-email").forEach((link) => {
    const address = `${link.dataset.user}@${link.dataset.domain}`;
    link.href = `mailto:${address}`;
    link.textContent = address;
  });
}

// `document$` fires on every page load, including instant navigation.
document$.subscribe(revealEmails);
