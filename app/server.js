import "dotenv/config";
import express from "express";
import cors from "cors";
import Database from "better-sqlite3";

const app = express();


app.use(cors({ origin: process.env.FRONTEND_URL }));
app.use(express.json());


const db = new Database(process.env.DATABASE_URL.replace("sqlite:///", ""));

// Example: create table on startup
db.exec(`CREATE TABLE IF NOT EXISTS members (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL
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

app.listen(4000, () => console.log("Backend on http://localhost:4000"));   
