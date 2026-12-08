# Experiment 21: Cross-Browser Testing and Optimization

**Course:** Introduction to Web Technologies (`26CSE0106`)  
**Student:** Jatin Sharma (`B.E. CSE`, Group `G9`)

## Objective

To test a responsive college event webpage across browsers and screen sizes, identify compatibility issues, and apply basic optimizations to improve loading performance.

## Source Files

- [`after/index.html`](after/index.html)
- [`after/css/style.css`](after/css/style.css)

## Output Screenshots

- **Fig. 21.1:** Before: on iPhone SE the fixed-width layout (1100px cards, 700px table) is shrunk and hard to read

  ![Fig. 21.1](screenshots/fig-21-1.png)

- **Fig. 21.2:** Before: Network tab (cache disabled): 17 requests, 15.0 MB transferred

  ![Fig. 21.2](screenshots/fig-21-2.png)

- **Fig. 21.3:** Before: Lighthouse (mobile) performance score 72

  ![Fig. 21.3](screenshots/fig-21-3.png)

- **Fig. 21.4:** After: mobile layout fits the screen; cards stack and the table scrolls inside its wrapper

  ![Fig. 21.4](screenshots/fig-21-4.png)

- **Fig. 21.5:** After: tablet (iPad Mini) layout with two cards per row

  ![Fig. 21.5](screenshots/fig-21-5.png)

- **Fig. 21.6:** After: Network tab: 15 requests, 47.9 kB transferred

  ![Fig. 21.6](screenshots/fig-21-6.png)

- **Fig. 21.7:** After: Lighthouse (mobile) Performance 96, Accessibility 100, Best Practices 96, SEO 100

  ![Fig. 21.7](screenshots/fig-21-7.png)
