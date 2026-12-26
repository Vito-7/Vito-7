const { readFileSync } = require("node:fs");
const { resolve } = require("node:path");

const calendar = JSON.parse(readFileSync(process.env.PUBLIC_CALENDAR_PATH, "utf8"));
const theme = JSON.parse(readFileSync("theme.json", "utf8"));
const username = process.env.GITHUB_USERNAME;

// Feed Platane's pinned renderer the same signed-out calendar used by the statistics.
globalThis.fetch = async (url, options) => {
  if (url !== "https://api.github.com/graphql" ||
      JSON.parse(options.body).variables.login !== username) {
    throw new Error("Unexpected data request from the SVG renderer");
  }
  return Response.json({ data: { user: { contributionsCollection: { contributionCalendar: calendar } } } });
};

process.env.INPUT_GITHUB_USER_NAME = username;
process.env.INPUT_OUTPUTS = "assets/snake.svg?color_snake=" + theme.snake_color +
  "&color_dots=" + theme.snake_dots;
require(resolve(process.argv[2]));
