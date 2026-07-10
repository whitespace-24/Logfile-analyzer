import matplotlib
matplotlib.use('Agg')  # Required for Flask
import matplotlib.pyplot as plt
from io import BytesIO
import base64

def generate_time_plot(csv_path, for_download=False):
    # Read data
    times = []
    with open(csv_path, 'r') as f:
        #skkip header
        next(f)  
        for line in f:
            parts = line.strip().split(',')
            if len(parts) > 1:
                time = parts[1].split()[3]  # extract HH:MM:SS
                times.append(time)
    
    # count events per second
    counts = {}
    for t in times:
        counts[t] = counts.get(t, 0) + 1
    
    # Create plot
    plt.figure(figsize=(10, 4))
    plt.plot(list(counts.keys()), list(counts.values()))
    plt.title('Events Per Second')
    plt.xticks(rotation=45)
    
    # Save image
    img = BytesIO()
    plt.savefig(img, format='png')
    plt.close()
    img.seek(0)
    return img if for_download else base64.b64encode(img.getvalue()).decode('utf-8')

def generate_level_plot(csv_path, for_download=False):
    levels = []
    with open(csv_path, 'r') as f:
        next(f)  # Skip header
        for line in f:
            parts = line.strip().split(',')
            if len(parts) > 2:
                levels.append(parts[2].lower())  # "error" or "notice"
    
    # Count levels
    counts = {
        'notice': levels.count('notice'),
        'error': levels.count('error')
    }
    
    # Create plot
    plt.figure()
    plt.pie(counts.values(), labels=counts.keys(), autopct='%1.1f%%')
    plt.title('Log Level Distribution')
    
    # Save image
    img = BytesIO()
    plt.savefig(img, format='png')
    plt.close()
    img.seek(0)
    return img if for_download else base64.b64encode(img.getvalue()).decode('utf-8')
def generate_event_plot(csv_path, for_download=False):
    """Simple bar chart of event codes"""
    events = []
    with open(csv_path, 'r') as f:
        next(f)  # Skip header
        for line in f:
            parts = line.strip().split(',')
            if len(parts) > 4:
                events.append(parts[4].strip())  
    
    #Count events
    counts = {}

#Loop through the event codes
    for i in range(1, 7):
        event_code = f'E{i}' 
        event_count = events.count(event_code)  #Count occurrences of the event code
        counts[event_code] = event_count  #Store the count in the dictionary

    
    #Create plot
    plt.figure()
    plt.bar(counts.keys(), counts.values())
    plt.title('Event Code Distribution')
    
    #Save image
    img = BytesIO()
    plt.savefig(img, format='png')
    plt.close()
    img.seek(0)
    return img if for_download else base64.b64encode(img.getvalue()).decode('utf-8')