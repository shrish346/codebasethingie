// Read-only: test database helpers.
const mongoose = require('mongoose');
const { MongoMemoryServer } = require('mongodb-memory-server');

let server;

async function startDb() {
  server = await MongoMemoryServer.create();
  await mongoose.connect(server.getUri());
}

async function clearDb() {
  const collections = Object.values(mongoose.connection.collections);
  await Promise.all(collections.map((collection) => collection.deleteMany({})));
}

async function stopDb() {
  await mongoose.disconnect();
  if (server) await server.stop();
}

module.exports = { startDb, clearDb, stopDb };
