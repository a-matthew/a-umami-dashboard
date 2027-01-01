## As an Operator, I want to see more data about my websites
- Add more metrics than page paths (e.g. referrers, countries, browsers, devices).
- Show visits over time.
- Show all paths of a website, not only the first 10.

## As an Operator, I want a redesigned GUI
- Improve the overall layout, with an overview of all websites.
- Add a dark theme.
- Load the data in the background, so the window opens at once.

## As an Operator, I want to change an API key without rebuilding the AppImage
- Read `.env` from outside the AppImage.

## As an Operator, I want a smaller AppImage
- Replace `PySide6` with `PySide6-Essentials`, if the app works with it.
- Find other ways to reduce the size (about 300 MiB as of 1.0.0), e.g. leaving out packages the app does not need to run.
