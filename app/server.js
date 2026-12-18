import "dotenv/config";
import express from "express";
import cors from "cors";
import Database from "better-sqlite3";

const app = express();

app.use(cors({ origin: process.env.FRONTEND_URL }));
app.use(express.json());

const db = new Database(process.env.DATABASE_URL.replace("sqlite:///", ""));

db.exec(`CREATE TABLE IF NOT EXISTS members (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  renewed INTEGER DEFAULT 0
)`);

db.exec(`CREATE TABLE IF NOT EXISTS tournaments (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  date TEXT
)`);

db.exec(`CREATE TABLE IF NOT EXISTS scores (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  member_id INTEGER,
  tournament_id INTEGER,
  score INTEGER,
  FOREIGN KEY (member_id) REFERENCES members(id),
  FOREIGN KEY (tournament_id) REFERENCES tournaments(id)
)`);

db.exec(`CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  date TEXT
)`);

db.exec(`CREATE TABLE IF NOT EXISTS scholarships (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  description TEXT
)`);

db.exec(`CREATE TABLE IF NOT EXISTS scholarship_candidates (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  member_id INTEGER,
  scholarship_id INTEGER,
  status TEXT DEFAULT 'pending',
  FOREIGN KEY (member_id) REFERENCES members(id),
  FOREIGN KEY (scholarship_id) REFERENCES scholarships(id)
)`);

app.get("/api/members", (req, res) => {
  const rows = db.prepare("SELECT * FROM members").all();
  res.json(rows);
});

app.post("/api/members", (req, res) => {
  const { name } = req.body;
  const info = db.prepare("INSERT INTO members (name) VALUES (?)").run(name);
  res.json({ id: info.lastInsertRowid, name });
});

app.post("/api/members/:id/renew", (req, res) => {
  const { id } = req.params;
  const info = db.prepare("UPDATE members SET renewed = 1 WHERE id = ?").run(id);
  res.json({ updated: info.changes });
});

app.get("/api/tournaments", (req, res) => {
  const rows = db.prepare("SELECT * FROM tournaments").all();
  res.json(rows);
});

app.get("/api/scores", (req, res) => {
  const rows = db.prepare("SELECT * FROM scores").all();
  res.json(rows);
});

app.get("/api/events", (req, res) => {
  const { upcoming } = req.query;
  let rows;
  if (upcoming === "true") {
    rows = db.prepare("SELECT * FROM events WHERE date > date('now')").all();
  } else {
    rows = db.prepare("SELECT * FROM events").all();
  }
  res.json(rows);
});

app.get("/api/scholarships", (req, res) => {
  const rows = db.prepare("SELECT * FROM scholarships").all();
  res.json(rows);
});

app.get("/api/scholarships/candidates", (req, res) => {
  const limit = parseInt(req.query.limit) || 10;
  const rows = db.prepare("SELECT * FROM scholarship_candidates LIMIT ?").all(limit);
  res.json(rows);
});

app.listen(process.env.PORT || 4000, () => console.log("Backend running"));    
