from datetime import datetime
import sys, json, os

file= "tasks.json"

def load_tasks():
    if not os.path.exists(file):
        return[]
    with open(file,"r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return[]

def save_tasks(tasks):
    with open(file,"w") as f:
        json.dump(tasks ,f,indent=2)

def main():
    if len(sys.argv)<2:
        print("usage: python task_cli.py <command> [aguements]")
        return

    command= sys.argv[1]
    tasks=load_tasks()

    if command=="add":
        if len(sys.argv)<3:
            print("error: please provide a task description.")
            return
        task_id=max([t["id"] for t in tasks],default=0)+1
        now=datetime.now().isoformat(timespec="seconds")
        tasks.append({

            "id":task_id,
            "description": sys.argv[2],
            "status": "todo",
            "createdAt":now,
            "updatedAt":now,


        })
        save_tasks(tasks)
        print(f"task added successfully")
    elif command=="list":
        filter_status = sys.argv[2] if len(sys.argv)>=3 else None
        for t in tasks:
            if filter_status is None or t['status']== filter_status:
                print(f"[{t['id']}] {t['description']} ({t['status']})")
    else:
        print(f"unknown command: {command}")

if __name__ == "__main__":
    main()

