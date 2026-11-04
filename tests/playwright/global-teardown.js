const fs = require("node:fs");

module.exports = async () => {
  const databasePath = process.env.PLAYWRIGHT_TEST_DATABASE_PATH;
  if (!databasePath) {
    return;
  }

  for (const suffix of ["", "-journal", "-shm", "-wal"]) {
    fs.rmSync(`${databasePath}${suffix}`, { force: true });
  }

  const resultsPath = process.env.PLAYWRIGHT_TEST_RESULTS_PATH;
  if (resultsPath) {
    fs.rmSync(resultsPath, { recursive: true, force: true });
  }
};
