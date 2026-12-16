# Convert titles into clean URL slugs and ensure uniqueness across a registry.
# Practice: unicodedata normalization, regular expressions, and sets.
import re
import unicodedata


def slugify(text):
    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    cleaned = re.sub(r"[^a-zA-Z0-9\s-]", "", ascii_text).strip().lower()
    slug = re.sub(r"[\s-]+", "-", cleaned)
    if not slug:
        raise ValueError("Title produces an empty slug.")
    return slug


class SlugRegistry:
    def __init__(self):
        self.used = set()

    def register(self, title):
        base = slugify(title)
        candidate = base
        suffix = 2
        while candidate in self.used:
            candidate = f"{base}-{suffix}"
            suffix += 1
        self.used.add(candidate)
        return candidate


def main():
    print("URL Slug Generator - normalize titles and deduplicate colliding slugs.")
    registry = SlugRegistry()
    while True:
        print("\n1. Generate & register slug\n2. List registered slugs\n3. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            try:
                slug = registry.register(input("Title: "))
                print("Slug:", slug)
            except ValueError as error:
                print(error)
        elif choice == "2":
            for item in sorted(registry.used):
                print("-", item)
        elif choice == "3":
            break
        else:
            print("Choose an option from 1 to 3.")


if __name__ == "__main__":
    main()
