const os = require("node:os");
const path = require("node:path");
const { randomUUID } = require("node:crypto");
const { existsSync } = require("node:fs");
const { defineConfig } = require("@playwright/test");

const virtualEnvPython = path.join(
  process.cwd(),
  ".venv",
  process.platform === "win32" ? "Scripts/python.exe" : "bin/python"
);
const python =
  process.env.PYTHON ||
  (existsSync(virtualEnvPython)
    ? virtualEnvPython
    : process.platform === "win32"
      ? "python"
      : "python3");
const testDatabasePath = path.join(
  os.tmpdir(),
  `library-playwright-${randomUUID()}.db`
);
const testResultsPath = path.join(
  os.tmpdir(),
  `library-playwright-results-${randomUUID()}`
);
const testDatabaseUrl = `sqlite:///${testDatabasePath}`;

process.env.PLAYWRIGHT_TEST_DATABASE_PATH = testDatabasePath;
process.env.PLAYWRIGHT_TEST_RESULTS_PATH = testResultsPath;

module.exports = defineConfig({
  testDir: "./tests/playwright",
  outputDir: testResultsPath,
  fullyParallel: true,
  reporter: "list",
  use: {
    baseURL: "http://127.0.0.1:8765",
  },
  webServer: {
    command: `${python} -m uvicorn app.main:app --host 127.0.0.1 --port 8765`,
    cwd: process.cwd(),
    url: "http://127.0.0.1:8765/docs",
    reuseExistingServer: false,
    timeout: 30_000,
    env: {
      LIBRARY_DATABASE_URL: testDatabaseUrl,
    },
  },
  globalTeardown: "./tests/playwright/global-teardown.js",
});
