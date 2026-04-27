# Disk Scheduling Algorithms Implementation

def fcfs(requests, head):
    seek_time = 0
    sequence = []

    for req in requests:
        sequence.append(req)
        seek_time += abs(head - req)
        head = req

    print("\nFCFS Sequence:", sequence)
    print("Total Seek Time:", seek_time)
    return seek_time


def sstf(requests, head):
    seek_time = 0
    sequence = []
    requests = requests.copy()

    while requests:
        nearest = min(requests, key=lambda x: abs(x - head))
        sequence.append(nearest)
        seek_time += abs(head - nearest)
        head = nearest
        requests.remove(nearest)

    print("\nSSTF Sequence:", sequence)
    print("Total Seek Time:", seek_time)
    return seek_time


def scan(requests, head, disk_size):
    seek_time = 0
    sequence = []

    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    left.sort(reverse=True)
    right.sort()

    # Move right
    for r in right:
        sequence.append(r)
        seek_time += abs(head - r)
        head = r

    # Go to end
    seek_time += abs(head - (disk_size - 1))
    head = disk_size - 1

    # Move left
    for r in left:
        sequence.append(r)
        seek_time += abs(head - r)
        head = r

    print("\nSCAN Sequence:", sequence)
    print("Total Seek Time:", seek_time)
    return seek_time


def cscan(requests, head, disk_size):
    seek_time = 0
    sequence = []

    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    left.sort()
    right.sort()

    # Move right
    for r in right:
        sequence.append(r)
        seek_time += abs(head - r)
        head = r

    # Go to end
    seek_time += abs(head - (disk_size - 1))
    head = 0

    # Jump to beginning
    seek_time += disk_size - 1

    # Continue left side
    for r in left:
        sequence.append(r)
        seek_time += abs(head - r)
        head = r

    print("\nC-SCAN Sequence:", sequence)
    print("Total Seek Time:", seek_time)
    return seek_time


# ---------------- MAIN PROGRAM ---------------- #

requests = list(map(int, input("Enter disk requests (space separated): ").split()))
head = int(input("Enter initial head position: "))
disk_size = int(input("Enter disk size: "))

print("\n--- Disk Scheduling Algorithms ---")

fcfs_time = fcfs(requests, head)
sstf_time = sstf(requests, head)
scan_time = scan(requests, head, disk_size)
cscan_time = cscan(requests, head, disk_size)

# Comparison
print("\n--- Performance Comparison ---")
print(f"FCFS Seek Time: {fcfs_time}")
print(f"SSTF Seek Time: {sstf_time}")
print(f"SCAN Seek Time: {scan_time}")
print(f"C-SCAN Seek Time: {cscan_time}")