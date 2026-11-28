
from flask import Flask, jsonify, request, render_template_string
import sqlite3
import os

app = Flask(__name__)

DB_NAME = os.path.join(os.path.dirname(__file__), "team.db")

def initialize_database():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS team_members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            status TEXT DEFAULT 'Available',
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM team_members"
    ).fetchone()[0]

    if count == 0:
        names = ["Spoorthi", "Rahul", "Priya", "Arjun", "Sneha"]
        conn.executemany(
            "INSERT INTO team_members (name) VALUES (?)",
            [(name,) for name in names]
        )

    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Team Availability Tracker</title>
        <style>
            body {
                font-family: Arial;
                background: #f4f6f9;
                padding: 25px;
            }
            h1, .subtitle { text-align: center; }
            .stats {
                display: flex;
                justify-content: center;
                gap: 15px;
                flex-wrap: wrap;
            }
            .stat, .member {
                background: white;
                padding: 20px;
                border-radius: 10px;
                margin: 12px auto;
                max-width: 550px;
            }
            .stat { min-width: 100px; text-align: center; }
            .member {
                display: flex;
                justify-content: space-between;
                align-items: center;
            }
            select { padding: 8px; border-radius: 6px; }
        </style>
    </head>
    <body>
        <h1>👥 Team Availability Tracker</h1>
        <p class="subtitle">Monitor and manage your team's availability</p>

        <div class="stats">
            <div class="stat">🟢 Available<h2 id="available">0</h2></div>
            <div class="stat">🔴 Busy<h2 id="busy">0</h2></div>
            <div class="stat">🟡 Away<h2 id="away">0</h2></div>
        </div>

        <p id="message" style="text-align:center">Loading...</p>
        <div id="team"></div>

        <script>
        async function loadTeam() {
            try {
                const response = await fetch("/api/team");
                const members = await response.json();

                document.getElementById("available").innerText =
                    members.filter(m => m.status === "Available").length;
                document.getElementById("busy").innerText =
                    members.filter(m => m.status === "Busy").length;
                document.getElementById("away").innerText =
                    members.filter(m => m.status === "Away").length;

                document.getElementById("team").innerHTML =
                    members.map(m => `
                        <div class="member">
                            <b>${m.name}</b>
                            <select onchange="updateStatus(${m.id}, this.value)">
                                ${["Available", "Busy", "Away"].map(s =>
                                    `<option value="${s}" ${m.status === s ? "selected" : ""}>${s}</option>`
                                ).join("")}
                            </select>
                        </div>
                    `).join("");

                document.getElementById("message").innerText =
                    "Team status loaded successfully!";
            } catch (error) {
                document.getElementById("message").innerText =
                    "Unable to load team members.";
            }
        }

        async function updateStatus(id, status) {
            const response = await fetch("/api/update/" + id, {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({status: status})
            });

            if (response.ok) {
                document.getElementById("message").innerText =
                    "Status updated successfully!";
                loadTeam();
            } else {
                document.getElementById("message").innerText =
                    "Status update failed.";
            }
        }

        loadTeam();
        setInterval(loadTeam, 10000);
        </script>
    </body>
    </html>
    """)

@app.route("/api/team")
def get_team():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    members = conn.execute(
        "SELECT * FROM team_members"
    ).fetchall()
    conn.close()
    return jsonify([dict(member) for member in members])

@app.route("/api/update/<int:member_id>", methods=["POST"])
def update_status(member_id):
    data = request.get_json(silent=True) or {}
    status = data.get("status")

    if status not in ["Available", "Busy", "Away"]:
        return jsonify({"error": "Invalid status"}), 400

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.execute("""
        UPDATE team_members
        SET status = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (status, member_id))
    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Member not found"}), 404

    return jsonify({"message": "Status updated successfully"})

if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000, debug=False)
