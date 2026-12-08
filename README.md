# The Infinite Body Coaching Website

Welcome to the repository for my coaching website! This project serves as an introduction platform for new clients to learn about my coaching services. It is an ongoing work in progress, with features and content being updated frequently. The maintained public site is hosted on Cloudflare Pages, with selected legacy content originating from a static WordPress export.

---

## Purpose

The primary goal of this website is to:

- Introduce clients to my coaching services.
- Showcase the evolution of the website’s design and functionality over time.
- Provide integration with APIs such as Garmin, OURA, and IOS to expand my analytics offering.

---

## Technologies Used

- **Cloudflare Pages** for hosting.
- **Visual Studio Code** for development.
- **WordPress CMS** for back-end content management.
- **APIs** integration planned for Garmin, OURA, and IOS.

---

## Features

- A simple, responsive design for client engagement.
- Ongoing API integration for expanded functionality.
- Documentation and growth tracking through this repository.
- Headless Deployment for speed.

---

## Growth Tracking with Screenshots

To illustrate the development journey, this repository includes screenshots of the website at various stages. These are embedded below to show the website’s evolution.

### Home Page
![Home Page Screenshot](https://drive.google.com/uc?id=11hT8iYkgnFlPv9kcJZZsqj7VyXj9bzb9)

### Bookings Page
![Bookings Page Screenshot](https://drive.google.com/uc?id=1dMPJD_2ZbteJIbdzzB9kKVcus4p-1b-P)

---

## Website URL

Visit the live website here: [The Infinite Body Coaching Website](https://www.theinfinitebody.com/)

## Deployment

The source homepage is `index-v2.html`, but Cloudflare requires the packaged
release to contain `index.html` at its root. Always deploy through the guarded
release script:

```sh
sh tools/deploy-site.sh --branch=main
```

The script assembles only public files, verifies the homepage entry document,
and deploys the resulting directory to the `tib-marketing` Pages project. Do
not run `wrangler pages deploy .`; deploying the repository root omits the
packaged `index.html` and makes `/` return 404.
