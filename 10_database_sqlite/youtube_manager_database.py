import sqlite3

conn = sqlite3.connect("youtube_manager.db")

cur = conn.cursor()

cur.execute('''
    CREATE TABLE IF NOT EXISTS videos (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            time TEXT NOT NULL
    )
''')

def list_all_videos():
    print("\n" + "*" * 100 + "\n")
    cur.execute("SELECT * FROM videos")
    rows = cur.fetchall()
    if not rows:
        print("No video found!")
    else:
        for row in rows:
            print(row)

def add_videos(new_name,new_time):
    cur.execute("INSERT INTO videos (name,time) VALUES(?,?)",(new_name,new_time))
    conn.commit()
    print("Video is added")

def update_videos(video_id,new_name,new_time):
    cur.execute("UPDATE videos SET name = ?, time = ? WHERE id = ?",(new_name,new_time,video_id))
    conn.commit()
    print("Video updated." if cur.rowcount else f"No video with id {video_id}.")
    

def delete_videos(video_id):
    cur.execute("DELETE FROM videos WHERE id = ?",(video_id,))
    conn.commit()
    list_all_videos()
    print("Video deleted." if cur.rowcount else f"No video with id {video_id}.")


def ask_id(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("Please Enter a Valid number.")
        return None

def ask_text(prompt):
    value = input(prompt).strip()
    if not value:
        print("This field can't be empty")
    return value

def main():
    try:
        while True:
            print("\n Youtube Manager | Choose an option \n")
          
            print("1. List all Videos")
            print("2. Add a new video")
            print("3. Update a video")
            print("4. Delete a video")
            print("5. Exist the app")
            print("\n")
            choice = input("Enter your choice: ")

            # match choice:
            #     case "1":
            #         list_all_videos()
            if choice == "1":
                list_all_videos()
            elif choice == "2":
                name = ask_text("Enter video name: ")
                time = ask_text("Enter video time: ")
                add_videos(name,time)
            elif choice == "3":
                video_id = ask_id("Enter the Video id no to update: ")
                name = ask_text("Enter video name: ")
                time = ask_text("Enter video time: ")
                update_videos(video_id,name,time)
            elif choice == "4":
                video_id = ask_id("Enter the video id to be deleted: ")
                delete_videos(video_id)
            elif choice == "5":
                break
            else:
                print("Invalid Input")
    finally:
        conn.close()

if __name__ == "__main__":
    main()