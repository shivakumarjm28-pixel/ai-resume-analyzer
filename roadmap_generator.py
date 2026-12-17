def generate_roadmap(missing, skills):
    topics = dict(zip(skills["skill"], skills["learn"]))
    return [f"Week {i}: {skill} - {topics.get(skill, 'Learn the basics and build a mini project')}"
            for i, skill in enumerate(missing, 1)]
