import csv
import random
import webbrowser
import os
import argparse

def load_visited_links(visited_file):
    """Load previously visited links from file"""
    if os.path.exists(visited_file):
        with open(visited_file, 'r') as f:
            return set(line.strip() for line in f if line.strip())
    return set()

def save_visited_link(visited_file, link):
    """Append a link to the visited file"""
    with open(visited_file, 'a') as f:
        f.write(link + '\n')

def clear_visited_file(visited_file):
    """Clear the visited file"""
    if os.path.exists(visited_file):
        os.remove(visited_file)
        print(f"Cleared {visited_file}")
    else:
        print(f"{visited_file} does not exist")

def get_last_visited_link(visited_file):
    """Get the last link from visited file"""
    if os.path.exists(visited_file):
        with open(visited_file, 'r') as f:
            lines = [line.strip() for line in f if line.strip()]
            if lines:
                return lines[-1]
    return None

def read_links_from_csv(csv_file):
    """Read all links from CSV file"""
    links = []
    with open(csv_file, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            # Extract non-empty links from each row
            links.extend([link.strip() for link in row if link.strip()])
    return links

def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Random link opener from CSV file')
    parser.add_argument('file', nargs='?', default='links.csv', 
                        help='CSV file containing links (default: links.csv)')
    parser.add_argument('-c', '--clear', action='store_true',
                        help='Clear the visited file before running')
    parser.add_argument('-p', '--previous', action='store_true',
                        help='Open the last visited link')
    
    args = parser.parse_args()
    
    csv_file = args.file
    visited_file = 'visited.txt'
    
    # Handle --previous flag
    if args.previous:
        last_link = get_last_visited_link(visited_file)
        if last_link:
            print(f"Opening last visited link: {last_link}")
            webbrowser.open(last_link)
        else:
            print("No previous links found in visited file")
        return
    
    # Handle --clear flag
    if args.clear:
        clear_visited_file(visited_file)
    
    # Load all links from CSV
    all_links = read_links_from_csv(csv_file)
    
    if not all_links:
        print("No links found in CSV file")
        return
    
    # Load visited links
    visited = load_visited_links(visited_file)
    
    # Filter unvisited links
    unvisited = [link for link in all_links if link not in visited]
    
    if not unvisited:
        print("All links have been visited!")
        print(f"Total links: {len(all_links)}, Visited: {len(visited)}")
        return
    
    # Pick a random unvisited link
    selected_link = random.choice(unvisited)
    
    print(f"Opening: {selected_link}")
    print(f"Progress: {len(visited) + 1}/{len(all_links)} links visited")
    
    # Open in browser
    webbrowser.open(selected_link)
    
    # Save to visited file
    save_visited_link(visited_file, selected_link)
    print(f"Link saved to {visited_file}")

if __name__ == "__main__":
    main()
