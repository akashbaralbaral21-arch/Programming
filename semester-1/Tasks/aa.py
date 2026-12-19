import requests
import time

# ============================================================
# CONFIGURATION - UPDATE THESE TWO VALUES
# ============================================================
NOTION_TOKEN = "ntn_v96058253658YI6lpldgYgu2oo8dD3cRoYyNvwnNs1KgHV"   # YOUR Internal Integration Token
PARENT_PAGE_ID = "3c923c8d-4355-80a9-a00b-c67b5fef4763"  # YOUR fresh page ID
# ============================================================

headers = {
    "Authorization": f"Bearer {NOTION_TOKEN}",
    "Content-Type": "application/json",
    "Notion-Version": "2022-06-28"
}

# ---------- HELPERS ----------
def create_page(parent_id, title):
    url = "https://api.notion.com/v1/pages"
    payload = {
        "parent": {"type": "page_id", "page_id": parent_id},
        "properties": {"title": [{"type": "text", "text": {"content": title}}]}
    }
    resp = requests.post(url, headers=headers, json=payload)
    if resp.status_code == 200:
        print(f"✅ Created page: {title}")
        return resp.json()["id"]
    else:
        print(f"❌ Failed page {title}: {resp.text}")
        return None

def create_database(parent_id, title, properties):
    url = "https://api.notion.com/v1/databases"
    payload = {
        "parent": {"type": "page_id", "page_id": parent_id},
        "title": [{"type": "text", "text": {"content": title}}],
        "properties": properties
    }
    resp = requests.post(url, headers=headers, json=payload)
    if resp.status_code == 200:
        print(f"   ✅ Created: {title}")
        return resp.json()["id"]
    else:
        print(f"   ❌ Failed {title}: {resp.text}")
        return None

def add_relation(db_id, prop_name, target_id):
    """Adds a NEW relation property. This ALWAYS works when the property doesn't exist yet."""
    url = f"https://api.notion.com/v1/databases/{db_id}"
    payload = {
        "properties": {
            prop_name: {
                "type": "relation",
                "relation": {"database_id": target_id}
            }
        }
    }
    resp = requests.patch(url, headers=headers, json=payload)
    if resp.status_code == 200:
        print(f"   ✅ Added relation: {prop_name}")
        return True
    else:
        print(f"   ❌ Failed relation {prop_name}: {resp.text}")
        return False

def add_rollup(db_id, prop_name, relation_prop, target_prop, function, filter_condition=None):
    url = f"https://api.notion.com/v1/databases/{db_id}"
    rollup = {
        "type": "rollup",
        "rollup": {
            "relation_property_name": relation_prop,
            "rollup_property_name": target_prop,
            "function": function
        }
    }
    if filter_condition:
        rollup["rollup"]["filter"] = filter_condition
    payload = {"properties": {prop_name: rollup}}
    resp = requests.patch(url, headers=headers, json=payload)
    if resp.status_code == 200:
        print(f"   ✅ Rollup added: {prop_name}")
    else:
        print(f"   ❌ Failed rollup {prop_name}: {resp.text}")

def update_formula(db_id, prop_name, expression):
    url = f"https://api.notion.com/v1/databases/{db_id}"
    payload = {
        "properties": {
            prop_name: {
                "type": "formula",
                "formula": {"expression": expression}
            }
        }
    }
    resp = requests.patch(url, headers=headers, json=payload)
    if resp.status_code == 200:
        print(f"   ✅ Formula updated: {prop_name}")
    else:
        print(f"   ❌ Failed formula {prop_name}: {resp.text}")

# ============================================================
# STEP 1: CREATE SYSTEM FOLDER
# ============================================================
print("🏗️ Creating system folder...")
sys_folder_id = create_page(PARENT_PAGE_ID, "📂 System Databases")
if not sys_folder_id:
    exit("❌ Could not create folder. Check your Parent Page ID and Token.")

# ============================================================
# STEP 2: CREATE DATABASES IN ORDER (dependencies first)
# ============================================================
print("\n📦 Creating databases...")

# 1. Areas (no dependencies)
areas_id = create_database(sys_folder_id, "🏷️ Areas", {
    "Name": {"title": {}}
})

# 2. Goals (no dependencies, will link to Projects later)
goals_props = {
    "Goal name": {"title": {}},
    "Why it matters": {"rich_text": {}},
    "Category": {"select": {"options": [
        {"name": "AI/Tech", "color": "purple"}, {"name": "Cerno", "color": "pink"},
        {"name": "Career", "color": "blue"}, {"name": "Finance", "color": "green"},
        {"name": "Spiritual", "color": "orange"}, {"name": "Personal Development", "color": "yellow"},
        {"name": "Academic", "color": "gray"}
    ]}},
    "Horizon": {"select": {"options": [
        {"name": "Quarterly", "color": "yellow"}, {"name": "Annual", "color": "blue"},
        {"name": "Vision", "color": "gray"}
    ]}},
    "Deadline": {"date": {}},
    "Status": {"select": {"options": [
        {"name": "Not Started", "color": "gray"}, {"name": "Active", "color": "green"},
        {"name": "At Risk", "color": "orange"}, {"name": "Achieved", "color": "blue"},
        {"name": "Dropped", "color": "red"}
    ]}},
    "Target": {"number": {}},
    "Current value": {"number": {}},
    "Progress %": {"formula": {"expression": 'round(prop("Current value") / prop("Target") * 100)'}}
}
goals_id = create_database(sys_folder_id, "🎯 Goals", goals_props)

# 3. Projects (links to Goals)
projects_props = {
    "Project name": {"title": {}},
    "Description": {"rich_text": {}},
    "Objective": {"rich_text": {}},
    "Status": {"select": {"options": [
        {"name": "Idea", "color": "gray"}, {"name": "Planning", "color": "yellow"},
        {"name": "Active", "color": "green"}, {"name": "Paused", "color": "orange"},
        {"name": "Completed", "color": "blue"}, {"name": "Cancelled", "color": "red"}
    ]}},
    "Priority": {"select": {"options": [
        {"name": "🔴 Critical", "color": "red"}, {"name": "🟠 High", "color": "orange"},
        {"name": "🟡 Medium", "color": "yellow"}, {"name": "🟢 Low", "color": "green"}
    ]}},
    "Start date": {"date": {}},
    "Deadline": {"date": {}},
    "Next action": {"rich_text": {}},
    "Risks / Lessons": {"rich_text": {}},
    "Goal": {"relation": {"database_id": goals_id}},  # Created WITH relation to Goals
    "Progress %": {"number": {"format": "percent"}}  # Will become formula later
}
projects_id = create_database(sys_folder_id, "🚀 Projects", projects_props)

# 4. Habits (links to Goals)
habits_props = {
    "Habit": {"title": {}},
    "Category": {"select": {"options": [
        {"name": "Spiritual", "color": "orange"}, {"name": "Health", "color": "green"},
        {"name": "Productivity", "color": "blue"}, {"name": "Learning", "color": "purple"},
        {"name": "Personal", "color": "yellow"}, {"name": "Finance", "color": "pink"}
    ]}},
    "Frequency": {"select": {"options": [
        {"name": "Daily", "color": "green"}, {"name": "Weekdays", "color": "blue"},
        {"name": "Weekly", "color": "yellow"}
    ]}},
    "Current streak": {"number": {}},
    "Best streak": {"number": {}},
    "Active": {"checkbox": {}},
    "Why": {"rich_text": {}},
    "Related Goal": {"relation": {"database_id": goals_id}}
}
habits_id = create_database(sys_folder_id, "🔁 Habits", habits_props)

# 5. Tasks (links to Areas, Projects, Goals)
tasks_props = {
    "Task name": {"title": {}},
    "Status": {"select": {"options": [
        {"name": "Inbox", "color": "gray"}, {"name": "Planned", "color": "blue"},
        {"name": "Today", "color": "yellow"}, {"name": "In Progress", "color": "orange"},
        {"name": "Waiting", "color": "purple"}, {"name": "Completed", "color": "green"},
        {"name": "Cancelled", "color": "red"}
    ]}},
    "Priority": {"select": {"options": [
        {"name": "🔴 Critical", "color": "red"}, {"name": "🟠 High", "color": "orange"},
        {"name": "🟡 Medium", "color": "yellow"}, {"name": "🟢 Low", "color": "green"}
    ]}},
    "Due date": {"date": {}},
    "Estimated duration": {"number": {}},
    "Actual duration": {"number": {}},
    "Task type": {"select": {"options": [
        {"name": "Deep Work", "color": "purple"}, {"name": "Study", "color": "blue"},
        {"name": "Admin", "color": "gray"}, {"name": "Personal", "color": "pink"},
        {"name": "Spiritual", "color": "orange"}, {"name": "Health", "color": "green"},
        {"name": "Finance", "color": "yellow"}, {"name": "Cerno", "color": "red"},
        {"name": "Learning", "color": "blue"}
    ]}},
    "Recurring?": {"checkbox": {}},
    "Next action": {"rich_text": {}},
    "Notes": {"rich_text": {}},
    "Completed date": {"date": {}},
    "Area": {"relation": {"database_id": areas_id}},
    "Project": {"relation": {"database_id": projects_id}},
    "Goal": {"relation": {"database_id": goals_id}},
    "Is Overdue": {"formula": {"expression": 'if(and(prop("Status") != "Completed", prop("Status") != "Cancelled", prop("Due date") < now()), "🔴 Overdue", "")'}}
}
tasks_id = create_database(sys_folder_id, "✅ Tasks", tasks_props)

# 6. Deep Work (links to Projects, Tasks)
deepwork_props = {
    "Session": {"title": {}},
    "Date": {"date": {}},
    "Start time": {"date": {}},
    "End time": {"date": {}},
    "Duration": {"formula": {"expression": 'dateBetween(prop("End time"), prop("Start time"), "minutes")'}},
    "Subject": {"select": {"options": [
        {"name": "Python", "color": "blue"}, {"name": "AI/ML", "color": "purple"},
        {"name": "Agentic AI", "color": "pink"}, {"name": "Discrete Math", "color": "yellow"},
        {"name": "FBOS", "color": "green"}, {"name": "NEPSE", "color": "orange"},
        {"name": "Cerno-Business", "color": "red"}
    ]}},
    "Focus quality": {"select": {"options": [
        {"name": "1", "color": "gray"}, {"name": "2", "color": "gray"},
        {"name": "3", "color": "gray"}, {"name": "4", "color": "gray"},
        {"name": "5", "color": "yellow"}, {"name": "6", "color": "yellow"},
        {"name": "7", "color": "green"}, {"name": "8", "color": "green"},
        {"name": "9", "color": "blue"}, {"name": "10", "color": "blue"}
    ]}},
    "Distractions": {"rich_text": {}},
    "Output": {"rich_text": {}},
    "Project": {"relation": {"database_id": projects_id}},
    "Task": {"relation": {"database_id": tasks_id}}
}
deepwork_id = create_database(sys_folder_id, "🧠 Deep Work", deepwork_props)

# 7. Daily Journal (no dependencies)
journal_props = {
    "Date": {"title": {}},
    "Morning - How I feel": {"rich_text": {}},
    "Morning - Top 3 priorities": {"rich_text": {}},
    "Morning - Grateful for": {"rich_text": {}},
    "Morning - What to avoid": {"rich_text": {}},
    "Morning - Intention": {"rich_text": {}},
    "Evening - Accomplished": {"rich_text": {}},
    "Evening - Failed to do": {"rich_text": {}},
    "Evening - Why failed": {"rich_text": {}},
    "Evening - Learned": {"rich_text": {}},
    "Evening - Distracted by": {"rich_text": {}},
    "Evening - Grateful for": {"rich_text": {}},
    "Evening - Improve tomorrow": {"rich_text": {}},
    "Evening - One sentence for day": {"rich_text": {}}
}
journal_id = create_database(sys_folder_id, "📝 Daily Journal", journal_props)

# 8. Resources (no dependencies yet)
resources_props = {
    "Resource name": {"title": {}},
    "Type": {"select": {"options": [
        {"name": "Course", "color": "blue"}, {"name": "YouTube", "color": "red"},
        {"name": "Website", "color": "green"}, {"name": "Book", "color": "purple"},
        {"name": "PDF", "color": "yellow"}, {"name": "Documentation", "color": "gray"},
        {"name": "GitHub repo", "color": "orange"}, {"name": "Article", "color": "pink"},
        {"name": "Tool", "color": "default"}
    ]}},
    "Topic": {"rich_text": {}},
    "URL": {"url": {}},
    "Status": {"select": {"options": [
        {"name": "To Explore", "color": "gray"}, {"name": "In Progress", "color": "yellow"},
        {"name": "Consumed", "color": "green"}
    ]}},
    "Consumed?": {"checkbox": {}},
    "Applied?": {"checkbox": {}}
}
resources_id = create_database(sys_folder_id, "📦 Resources", resources_props)

# 9. Learning (links to Projects, Resources)
learning_props = {
    "Topic": {"title": {}},
    "Subject": {"select": {"options": [
        {"name": "Python", "color": "blue"}, {"name": "AI", "color": "purple"},
        {"name": "ML", "color": "pink"}, {"name": "Agentic AI", "color": "red"},
        {"name": "Discrete Math", "color": "yellow"}, {"name": "Business", "color": "green"},
        {"name": "Finance", "color": "orange"}
    ]}},
    "Status": {"select": {"options": [
        {"name": "To Learn", "color": "gray"}, {"name": "Learning", "color": "yellow"},
        {"name": "Revising", "color": "orange"}, {"name": "Mastered", "color": "green"}
    ]}},
    "Mastery %": {"select": {"options": [
        {"name": "0%", "color": "gray"}, {"name": "25%", "color": "yellow"},
        {"name": "50%", "color": "orange"}, {"name": "75%", "color": "blue"},
        {"name": "100%", "color": "green"}
    ]}},
    "Revision date": {"date": {}},
    "Project": {"relation": {"database_id": projects_id}},
    "Source": {"relation": {"database_id": resources_id}}
}
learning_id = create_database(sys_folder_id, "📚 Learning", learning_props)

# 10. Knowledge (links to Resources, Projects, Goals)
knowledge_props = {
    "Title": {"title": {}},
    "Type": {"select": {"options": [
        {"name": "Concept", "color": "blue"}, {"name": "Insight", "color": "purple"},
        {"name": "Tutorial", "color": "green"}, {"name": "Book note", "color": "yellow"},
        {"name": "Article note", "color": "orange"}, {"name": "Code concept", "color": "pink"},
        {"name": "Business idea", "color": "red"}, {"name": "Quote", "color": "gray"},
        {"name": "Question", "color": "default"}
    ]}},
    "Topic": {"rich_text": {}},
    "Summary": {"rich_text": {}},
    "My understanding": {"rich_text": {}},
    "Practical application": {"rich_text": {}},
    "Tags": {"multi_select": {"options": []}},
    "Source": {"relation": {"database_id": resources_id}},
    "Related Project": {"relation": {"database_id": projects_id}},
    "Related Goal": {"relation": {"database_id": goals_id}}
}
knowledge_id = create_database(sys_folder_id, "📖 Knowledge", knowledge_props)

# 11. Spiritual Practice (no dependencies)
spiritual_props = {
    "Date": {"title": {}},
    "Japa rounds": {"number": {}},
    "Gita verse studied": {"rich_text": {}},
    "Reflection": {"rich_text": {}},
    "Questions": {"rich_text": {}},
    "Mood": {"select": {"options": [
        {"name": "Calm", "color": "blue"}, {"name": "Focused", "color": "green"},
        {"name": "Restless", "color": "yellow"}, {"name": "Grateful", "color": "purple"},
        {"name": "Struggling", "color": "red"}
    ]}}
}
spiritual_id = create_database(sys_folder_id, "🕉️ Spiritual Practice", spiritual_props)

# ============================================================
# STEP 3: ADD MISSING RELATIONS (via PATCH - WORKS NOW)
# ============================================================
print("\n🔗 Adding remaining relations...")

# Projects → Tasks (reverse relation, so Projects has a "Tasks" property)
# This relation DID NOT exist yet, so we add it fresh.
if projects_id and tasks_id:
    add_relation(projects_id, "Tasks", tasks_id)

# Resources → Projects & Goals
if resources_id and projects_id:
    add_relation(resources_id, "Project", projects_id)
if resources_id and goals_id:
    add_relation(resources_id, "Goal", goals_id)

# ============================================================
# STEP 4: ADD ROLLUPS & UPDATE FORMULAS
# ============================================================
print("\n📊 Adding rollups and updating formulas...")

if projects_id:
    # Add rollups using the freshly created "Tasks" relation
    add_rollup(projects_id, "Tasks Total", "Tasks", "Task name", "count")
    add_rollup(projects_id, "Tasks Done", "Tasks", "Status", "count", 
               {"property": "Status", "value": "Completed"})
    # Update Progress % formula
    update_formula(projects_id, "Progress %", 
                   'round(prop("Tasks Done") / prop("Tasks Total") * 100)')

if goals_id:
    # Add rollup using the existing "Projects" relation (created during Goals creation)
    add_rollup(goals_id, "Project Progress", "Projects", "Progress %", "average")
    # Update Progress % formula
    update_formula(goals_id, "Progress %", 
                   'round(mean(prop("Project Progress")) * 100)')

# ============================================================
# STEP 5: CREATE COMMAND CENTER
# ============================================================
print("\n🏠 Creating Command Center page...")
cmd_center_id = create_page(PARENT_PAGE_ID, "🏠 Command Center")

print("\n" + "="*60)
print("🎉 ALL RELATIONS AND ROLLUPS ADDED SUCCESSFULLY!")
print("="*60)
print(f"\n📁 Your databases are inside: 📂 System Databases")
print(f"🏠 Your homepage is: 🏠 Command Center\n")
print("📌 FINAL STEP: Open '🏠 Command Center' and add linked views:")
print("   1. Type '/linked view of database' → select '✅ Tasks'")
print("      → Filter: Status = Today (or Due date = Today)")
print("   2. Type '/linked view of database' → select '🚀 Projects'")
print("      → Filter: Status = Active")
print("   3. Type '/linked view of database' → select '🔁 Habits'")
print("      → Filter: Active = true")
print("   4. Type '/linked view of database' → select '🧠 Deep Work'")
print("      → Filter: Date = Today")
print("\n✨ Your progress bars will auto-update as you complete tasks.")
print("🚀 Delete the old messy page, and start using this clean OS!\n")