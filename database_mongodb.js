// DocuMindAI MongoDB indexes
// Run with: mongosh "mongodb://localhost:27017/documindai" database_mongodb.js

db.users.createIndex({ email: 1 }, { unique: true });
db.users.createIndex({ created_at: -1 });

db.notes.createIndex({ id: 1 }, { unique: true });
db.notes.createIndex({ user_id: 1, created_at: -1 });
db.notes.createIndex({ user_id: 1, deleted: 1 });

db.chats.createIndex({ id: 1 }, { unique: true });
db.chats.createIndex({ user_id: 1, created_at: -1 });
db.chats.createIndex({ note_id: 1 });
