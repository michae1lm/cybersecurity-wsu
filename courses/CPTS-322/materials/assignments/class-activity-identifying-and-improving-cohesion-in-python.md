# Class Activity – Identifying and Improving Cohesion in Python

**Due:** 2026-10-23 23:59

<div>

# **Class Activity – Identifying and Improving Cohesion in Python**

### **Objective**

Read each code snippet carefully.  
For every snippet:

1.  Identify the **type of cohesion** it represents.

2.  Write your reasoning in the table.

3.  Suggest how you could refactor or improve the design to make it more cohesive.

------------------------------------------------------------------------

## **Task 1**

    def helper():
        print("Connecting to server...")
        total = 0
        for i in range(5):
            total += i
        save_to_file("log.txt", "Finished")

| Snippet | Observed Cohesion Type | Reason |
|---------|------------------------|--------|
| A       | ?                      | ?      |

**Improve It:**  
Break unrelated actions into smaller, meaningful functions.

------------------------------------------------------------------------

## **Task 2**

    def handle_event(event_type, data):
        if event_type == "click":
            print("Clicked:", data)
        elif event_type == "keypress":
            print("Key pressed:", data)
        elif event_type == "hover":
            print("Hovered over:", data)

| Snippet | Observed Cohesion Type | Reason |
|---------|------------------------|--------|
| B       | ?                      | ?      |

**Improve It:**  
Think of ways to separate these actions or use individual handlers.

------------------------------------------------------------------------

## **Task 3**

    def startup_sequence():
        load_settings()
        connect_to_database()
        open_log_file()
        display_welcome_message()

| Snippet | Observed Cohesion Type | Reason |
|---------|------------------------|--------|
| C       | ?                      | ?      |

**Improve It:**  
Group startup operations by their specific purpose or subsystem.

------------------------------------------------------------------------

## **Task 4**

    settings = {"theme": "dark", "autosave": True}

    def read_settings():
        return settings["theme"]

    def update_settings(key, value):
        settings[key] = value

| Snippet | Observed Cohesion Type | Reason |
|---------|------------------------|--------|
| D       | ?                      | ?      |

**Improve It:**  
Consider whether these should belong to a single configuration component or class.

------------------------------------------------------------------------

## **Task 5**

    def process_order(order):
        items = validate_items(order)
        total = calculate_total(items)
        receipt = generate_receipt(order, total)
        email_receipt(receipt)

| Snippet | Observed Cohesion Type | Reason |
|---------|------------------------|--------|
| E       | ?                      | ?      |

**Improve It:**  
Evaluate if each step belongs here or could be modularized for clarity.

------------------------------------------------------------------------

## **Task 6**

    def prepare_student_profile(student):
        student.id = assign_id()
        student.status = "active"
        student.balance = 0
        notify_advisor(student)

| Snippet | Observed Cohesion Type | Reason |
|---------|------------------------|--------|
| F       | ?                      | ?      |

**Improve It:**  
Think about whether all these actions serve one single purpose or if they mix multiple responsibilities.

------------------------------------------------------------------------

### **Reflection Questions**

1.  Which task shows the *weakest cohesion*?

2.  Which one is closest to *functional cohesion*?

3.  How does increasing cohesion affect debugging and maintenance?

</div>
