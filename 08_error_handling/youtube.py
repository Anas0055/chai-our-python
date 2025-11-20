import json


def load_data():
    try:
        with open('youtube.txt', 'r') as file:
            return json.lode(file)
    except FileNotFoundError:
        return []

def save_data_helper(videos):
    with open('youtube.txt', 'w') as file:
        
    
    

def list_all_videos(videos):
    pass


def add_video(videos):
    pass
    

def update_video(videos):
    pass

def delete_video(videos):
    pass




def main():

    videos = load_data()
    while true:
        print("\n youtube manager | choose an aption")
        print("1. list a favourite videos ")
        print("2 add a youtube video ")
        print("3. update a youtube video details")
        print("4. delete a youtube video")
        print("5. exit the app")
        input = input("enter your choice")

        match choies:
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
                print("invalid choose")

if __name__ == "__main__":
    main()
    
