import json

file_name = 'youtube.txt'

def load_data():
    try:
        with open(file_name,'r') as file:# in read mode not write mode
            test =  json.load(file) # return string 
            # print(type (test)) # behind the scene this is json list
            return test
    except FileNotFoundError:
        return []

def save_data_helper(videos):
    with open(file_name,'w') as file:
        json.dump(videos, file)



def list_all_videos(videos):
    print("\n")
    print("*" * 70) 
    print("\n")
    for index,video in enumerate(videos, start= 1):
    # for vid in videos:
        print(f"{index}. {video['name']}, Duration: {video['time']}")
    print("\n")
    print("*" * 70) 
# [{'name':name,'time':time},{}]
def add_video(videos):
    name = input("Enter video name: ")
    time = input("Enter video time: ")
    videos.append({'name':name, 'time':time})
    save_data_helper(videos)


def update_video(videos):
    list_all_videos(videos)
    index = int(input("Enter the number to update the video: "))
    # validation 
    if 1 <= index <= len(videos):
        name = input("Enter the new video name: ")
        time = input("Enter the new video time: ")
        videos[index - 1] = {'name':name,'time':time}
        save_data_helper(videos)
    else:
        print("Invalid Index selected")

def delete_video(videos):
    list_all_videos(videos)
    index = int(input("Enter the video number to be deleted: "))
    if 1 <= index <= len(videos):
        del videos[index - 1]
        save_data_helper(videos)
    else:
        print("Invalid Index selected")

def main():
    videos = load_data()
    while True: 

        print("\n Youtube Manager | Choose an option")
        
        print("1. List all youtube videos ")
        print("2. Add a new youtube video ")
        print("3. Update the youtube Video")
        print("4. Delete the youtube video")
        print("5. Exist the app")
        
        choice =  input("Enter your choice: ")
        # print(videos)
        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                break
            case _:
                print("Invalid Choice")


if __name__ == "__main__":
    main()
