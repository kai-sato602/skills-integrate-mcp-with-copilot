"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
import os
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# Pydantic model for student profile
class StudentProfile(BaseModel):
    name: str
    email: str
    phone: str = ""
    twitter: str = ""
    instagram: str = ""
    linkedin: str = ""

# In-memory student database
students = {
    "michael@mergington.edu": {
        "name": "Michael Chen",
        "email": "michael@mergington.edu",
        "phone": "(555) 123-4001",
        "twitter": "@mchen",
        "instagram": "michael.chen",
        "linkedin": "michael-chen-001"
    },
    "daniel@mergington.edu": {
        "name": "Daniel Rodriguez",
        "email": "daniel@mergington.edu",
        "phone": "(555) 123-4002",
        "twitter": "@drodriguez",
        "instagram": "daniel.rodriguez",
        "linkedin": "daniel-rodriguez-002"
    },
    "emma@mergington.edu": {
        "name": "Emma Johnson",
        "email": "emma@mergington.edu",
        "phone": "(555) 123-4003",
        "twitter": "@ejohnson",
        "instagram": "emma.johnson",
        "linkedin": "emma-johnson-003"
    },
    "sophia@mergington.edu": {
        "name": "Sophia Lee",
        "email": "sophia@mergington.edu",
        "phone": "(555) 123-4004",
        "twitter": "@sophialee",
        "instagram": "sophia.lee",
        "linkedin": "sophia-lee-004"
    },
    "john@mergington.edu": {
        "name": "John Smith",
        "email": "john@mergington.edu",
        "phone": "(555) 123-4005",
        "twitter": "@jsmith",
        "instagram": "john.smith",
        "linkedin": "john-smith-005"
    },
    "olivia@mergington.edu": {
        "name": "Olivia Brown",
        "email": "olivia@mergington.edu",
        "phone": "(555) 123-4006",
        "twitter": "@obrown",
        "instagram": "olivia.brown",
        "linkedin": "olivia-brown-006"
    },
    "liam@mergington.edu": {
        "name": "Liam Garcia",
        "email": "liam@mergington.edu",
        "phone": "(555) 123-4007",
        "twitter": "@lgarcia",
        "instagram": "liam.garcia",
        "linkedin": "liam-garcia-007"
    },
    "noah@mergington.edu": {
        "name": "Noah Martinez",
        "email": "noah@mergington.edu",
        "phone": "(555) 123-4008",
        "twitter": "@nmartinez",
        "instagram": "noah.martinez",
        "linkedin": "noah-martinez-008"
    },
    "ava@mergington.edu": {
        "name": "Ava Wilson",
        "email": "ava@mergington.edu",
        "phone": "(555) 123-4009",
        "twitter": "@awilson",
        "instagram": "ava.wilson",
        "linkedin": "ava-wilson-009"
    },
    "mia@mergington.edu": {
        "name": "Mia Taylor",
        "email": "mia@mergington.edu",
        "phone": "(555) 123-4010",
        "twitter": "@mtaylor",
        "instagram": "mia.taylor",
        "linkedin": "mia-taylor-010"
    },
    "amelia@mergington.edu": {
        "name": "Amelia Anderson",
        "email": "amelia@mergington.edu",
        "phone": "(555) 123-4011",
        "twitter": "@aanderson",
        "instagram": "amelia.anderson",
        "linkedin": "amelia-anderson-011"
    },
    "harper@mergington.edu": {
        "name": "Harper Davis",
        "email": "harper@mergington.edu",
        "phone": "(555) 123-4012",
        "twitter": "@hdavis",
        "instagram": "harper.davis",
        "linkedin": "harper-davis-012"
    },
    "ella@mergington.edu": {
        "name": "Ella Miller",
        "email": "ella@mergington.edu",
        "phone": "(555) 123-4013",
        "twitter": "@emiller",
        "instagram": "ella.miller",
        "linkedin": "ella-miller-013"
    },
    "scarlett@mergington.edu": {
        "name": "Scarlett White",
        "email": "scarlett@mergington.edu",
        "phone": "(555) 123-4014",
        "twitter": "@swhite",
        "instagram": "scarlett.white",
        "linkedin": "scarlett-white-014"
    },
    "james@mergington.edu": {
        "name": "James Harris",
        "email": "james@mergington.edu",
        "phone": "(555) 123-4015",
        "twitter": "@jharris",
        "instagram": "james.harris",
        "linkedin": "james-harris-015"
    },
    "benjamin@mergington.edu": {
        "name": "Benjamin Clark",
        "email": "benjamin@mergington.edu",
        "phone": "(555) 123-4016",
        "twitter": "@bclark",
        "instagram": "benjamin.clark",
        "linkedin": "benjamin-clark-016"
    },
    "charlotte@mergington.edu": {
        "name": "Charlotte Lewis",
        "email": "charlotte@mergington.edu",
        "phone": "(555) 123-4017",
        "twitter": "@clewis",
        "instagram": "charlotte.lewis",
        "linkedin": "charlotte-lewis-017"
    },
    "henry@mergington.edu": {
        "name": "Henry Walker",
        "email": "henry@mergington.edu",
        "phone": "(555) 123-4018",
        "twitter": "@hwalker",
        "instagram": "henry.walker",
        "linkedin": "henry-walker-018"
    }
}

# In-memory activity database
activities = {
    "Chess Club": {
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
    },
    "Programming Class": {
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
    },
    "Gym Class": {
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "olivia@mergington.edu"]
    },
    "Soccer Team": {
        "description": "Join the school soccer team and compete in matches",
        "schedule": "Tuesdays and Thursdays, 4:00 PM - 5:30 PM",
        "max_participants": 22,
        "participants": ["liam@mergington.edu", "noah@mergington.edu"]
    },
    "Basketball Team": {
        "description": "Practice and play basketball with the school team",
        "schedule": "Wednesdays and Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "participants": ["ava@mergington.edu", "mia@mergington.edu"]
    },
    "Art Club": {
        "description": "Explore your creativity through painting and drawing",
        "schedule": "Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "participants": ["amelia@mergington.edu", "harper@mergington.edu"]
    },
    "Drama Club": {
        "description": "Act, direct, and produce plays and performances",
        "schedule": "Mondays and Wednesdays, 4:00 PM - 5:30 PM",
        "max_participants": 20,
        "participants": ["ella@mergington.edu", "scarlett@mergington.edu"]
    },
    "Math Club": {
        "description": "Solve challenging problems and participate in math competitions",
        "schedule": "Tuesdays, 3:30 PM - 4:30 PM",
        "max_participants": 10,
        "participants": ["james@mergington.edu", "benjamin@mergington.edu"]
    },
    "Debate Team": {
        "description": "Develop public speaking and argumentation skills",
        "schedule": "Fridays, 4:00 PM - 5:30 PM",
        "max_participants": 12,
        "participants": ["charlotte@mergington.edu", "henry@mergington.edu"]
    }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Validate student is not already signed up
    if email in activity["participants"]:
        raise HTTPException(
            status_code=400,
            detail="Student is already signed up"
        )

    # Add student
    activity["participants"].append(email)
    return {"message": f"Signed up {email} for {activity_name}"}


@app.delete("/activities/{activity_name}/unregister")
def unregister_from_activity(activity_name: str, email: str):
    """Unregister a student from an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Validate student is signed up
    if email not in activity["participants"]:
        raise HTTPException(
            status_code=400,
            detail="Student is not signed up for this activity"
        )

    # Remove student
    activity["participants"].remove(email)
    return {"message": f"Unregistered {email} from {activity_name}"}


# Student Profile Endpoints

@app.get("/students/{email}/profile")
def get_student_profile(email: str):
    """Get a student's profile with contact information"""
    if email not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    
    profile = students[email].copy()
    # Add participation history
    participation = []
    for activity_name, activity in activities.items():
        if email in activity["participants"]:
            participation.append(activity_name)
    
    profile["activities"] = participation
    profile["activity_count"] = len(participation)
    
    return profile


@app.put("/students/{email}/profile")
def update_student_profile(email: str, profile: StudentProfile):
    """Update a student's profile"""
    if email not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    
    students[email] = {
        "name": profile.name,
        "email": profile.email,
        "phone": profile.phone,
        "twitter": profile.twitter,
        "instagram": profile.instagram,
        "linkedin": profile.linkedin
    }
    
    return {"message": f"Profile updated for {email}"}


@app.get("/students/{email}/statistics")
def get_student_statistics(email: str):
    """Get participation statistics for a student"""
    if email not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    
    participation = []
    for activity_name, activity in activities.items():
        if email in activity["participants"]:
            participation.append(activity_name)
    
    return {
        "email": email,
        "name": students[email]["name"],
        "total_activities": len(participation),
        "activities": participation,
        "student_profile_link": f"/static/profile.html?email={email}"
    }


# Admin Endpoints

@app.get("/admin/statistics")
def get_admin_statistics():
    """Get overall participation statistics for admin view"""
    # Calculate statistics for all activities and students
    activity_stats = {}
    for activity_name, activity in activities.items():
        activity_stats[activity_name] = {
            "description": activity["description"],
            "participants_count": len(activity["participants"]),
            "max_participants": activity["max_participants"],
            "availability_percentage": round(
                (len(activity["participants"]) / activity["max_participants"]) * 100, 2
            ),
            "participants": activity["participants"]
        }
    
    # Calculate student participation stats
    student_stats = {}
    for email, student_info in students.items():
        participation = []
        for activity_name, activity in activities.items():
            if email in activity["participants"]:
                participation.append(activity_name)
        
        if participation or email in students:  # Include all students
            student_stats[email] = {
                "name": student_info["name"],
                "email": email,
                "activity_count": len(participation),
                "activities": participation
            }
    
    return {
        "total_students": len(students),
        "total_activities": len(activities),
        "activities": activity_stats,
        "students": student_stats,
        "admin_dashboard_link": "/static/admin.html"
    }


@app.get("/students")
def get_all_students():
    """Get list of all students (for directory/admin)"""
    student_list = []
    for email, info in students.items():
        # Count activities
        activity_count = sum(
            1 for activity in activities.values() 
            if email in activity["participants"]
        )
        
        student_list.append({
            "name": info["name"],
            "email": email,
            "phone": info.get("phone", ""),
            "activity_count": activity_count,
            "profile_link": f"/static/profile.html?email={email}"
        })
    
    return sorted(student_list, key=lambda x: x["name"])
