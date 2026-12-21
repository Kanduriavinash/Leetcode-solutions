int mySqrt(int x) {
    int beg=0,end=46341;
    unsigned int mid;
    while(beg <= end){
        mid=beg+(end-beg)/2;
        if (mid*mid==x){
            return mid;
        }
        else if (mid*mid>x){
            end=mid-1;
        }
        else{
            beg=mid+1;
        }
    }
    return end;
}