"""Small hand-written training data and job role profiles."""

# For each trait: (sentences showing HIGH trait, sentences showing LOW trait)
TRAINING_DATA = {
    "Openness": (
        ["designed a creative new solution", "explored emerging technologies and research",
         "learned new languages and experimented with ideas", "built an innovative prototype",
         "curious about art, design and writing"],
        ["followed the existing standard procedure", "performed routine repetitive data entry",
         "maintained the same process without changes", "preferred familiar tools and fixed methods"],
    ),
    "Conscientiousness": (
        ["organized schedules and met every deadline", "planned tasks and tracked progress carefully",
         "completed project on time with accurate documentation", "responsible for quality testing and detail",
         "achieved consistent attendance and disciplined study"],
        ["missed deadlines and left work incomplete", "worked without a plan or schedule",
         "rushed tasks and skipped testing", "casual approach with little documentation"],
    ),
    "Extraversion": (
        ["led a team and presented to clients", "organized events and spoke to large audiences",
         "networked with people and hosted workshops", "enthusiastic public speaking and debate",
         "negotiated sales with customers"],
        ["worked alone on backend tasks", "preferred quiet independent work",
         "individual research with minimal interaction", "avoided presentations and meetings"],
    ),
    "Agreeableness": (
        ["helped teammates and mentored juniors", "collaborated and supported the group",
         "volunteered to serve the community", "listened to customers with patience and empathy",
         "cooperated to resolve conflicts"],
        ["competed aggressively against colleagues", "criticized others and argued often",
         "focused only on personal targets", "refused to share credit or assist"],
    ),
    "Emotional Stability": (
        ["remained calm under pressure", "handled critical incidents with confidence",
         "adapted to setbacks and recovered quickly", "managed stressful deadlines steadily",
         "resolved urgent problems with composure"],
        ["felt anxious and overwhelmed by pressure", "worried frequently about mistakes",
         "struggled with stress and criticism", "gave up after setbacks and frustration"],
    ),
}

# Desired score (0-100) of each trait, in the same order as TRAINING_DATA
JOB_ROLES = {
    "Software Developer": [70, 80, 45, 60, 65],
    "Sales Executive": [60, 65, 85, 65, 75],
    "Team Leader": [65, 75, 75, 75, 80],
    "Customer Support": [50, 70, 65, 85,80],
}