class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        int n = nums.size();
        set<int>a;
        int i = 0;
        while(i < n){
            a.insert(nums[i++]);
        }
        return a.size() == n ? false : true ;
        
    }
};