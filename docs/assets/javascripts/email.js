// Rebuild the mailto link from the split data attributes (basic obfuscation, not a privacy boundary).
function revealEmails() {
  document.querySelectorAll("a.email-link").forEach((link) => {
    const address = `${link.dataset.user}@${link.dataset.domain}`;
    link.href = `mailto:${address}`;
    link.textContent = address;
  });
}

// `document$` fires on every page load, including instant navigation.
document$.subscribe(revealEmails);
