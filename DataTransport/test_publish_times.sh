#!/bin/bash

# One Publisher
echo "--- Timing One Publisher ---"
curr_time=$(date +%s) # current time
python publish_messages.py &>/dev/null #run publisher once
end_time=$(date +%s) # end time

one_pub_time=$((end_time - curr_time))
echo "Runtime for 1 publisher: $one_pub_time seconds"


# Three Publishers
echo -e "\n--- Timing Three Publishers ---"
curr_time=$(date +%s) # current time
for i in {1..3}; do
	python publish_messages.py &>/dev/null & #run in background
done
wait # wait for background jobs to finish
end_time=$(date +%s) # end time

three_pub_time=$((end_time - curr_time))
echo "Runtime for 3 publishers: $three_pub_time seconds"


#Difference in Publish Times
echo -e "\n--- Publishing Comparisions ---"
echo "Difference in times: $((three_pub_time - one_pub_time)) seconds"
