# Experiment 01: Client-Server Architecture & HTTP using Developer Tools

**Course:** Introduction to Web Technologies (`26CSE0106`)  
**Student:** Jatin Sharma (`B.E. CSE`, Group `G9`)

## Objective

To understand the client-server architecture of the web and to inspect HTTP requests and responses using the Network tab of the browser Developer Tools.

## Source Files

- [`index.html`](index.html)
- [`style.css`](style.css)

## Output Screenshots

- **Fig. 1.1:** Experiment 1 output (1)

  ![Fig. 1.1](screenshots/fig-1-1.png)

- **Fig. 1.2:** Webpage opened from the local web server at http://127.0.0.1:5500/index.html

  ![Fig. 1.2](screenshots/fig-1-2.png)

- **Fig. 1.3:** DevTools > Network tab: four HTTP requests (HTML, CSS, SVG image and favicon), all with status 200

  ![Fig. 1.3](screenshots/fig-1-3.png)

- **Fig. 1.4:** Headers of index.html: Request URL, Request Method GET, Status Code 200 OK and Remote Address

  ![Fig. 1.4](screenshots/fig-1-4.png)

- **Fig. 1.5:** Response headers sent by the server: Content-Length, Content-Type, Date, Last-Modified and Server

  ![Fig. 1.5](screenshots/fig-1-5.png)

- **Fig. 1.6:** Request headers sent by the browser: Accept, Accept-Encoding, Accept-Language, Connection and Host

  ![Fig. 1.6](screenshots/fig-1-6.png)

- **Fig. 1.7:** Requesting a missing page: the server responds with status code 404 Not Found (client error)

  ![Fig. 1.7](screenshots/fig-1-7.png)
