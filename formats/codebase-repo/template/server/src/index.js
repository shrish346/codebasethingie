const createApp = require('./app');
const { connect } = require('./db');
const seed = require('./seed');

const PORT = Number(process.env.PORT) || 4000;

async function main() {
  await connect();
  const inserted = await seed();
  if (inserted > 0) {
    console.log(`Seeded ${inserted} records`);
  }
  createApp().listen(PORT, () => {
    console.log(`API listening on http://localhost:${PORT}`);
  });
}

main().catch((err) => {
  console.error('Failed to start server:', err);
  process.exit(1);
});
