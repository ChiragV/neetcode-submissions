class Solution 
{
    
    public boolean isAnagram(String s, String t) 
    {
        Map<Character,Integer> map=new HashMap();
        for(int i=0;i<s.length();i++)
        {
            Character key=s.charAt(i);
            map.put(key,map.getOrDefault(key,0)+1);
        }
        System.out.println(map);
        for(int i=0;i<t.length();i++)
        {
             Character pos=t.charAt(i);
             //System.out.println(pos);
             Integer pos2=map.get(pos);
             if(pos2 == null)
             return false;
             if((pos2-1)==0)
             {
                System.out.println("size before "+map.size());
                System.out.println("removing "+pos);
                map.remove(pos);
                System.out.println("size after "+map.size());
             }
             else
            map.put(pos,pos2-1);
        }
        System.out.println(map);
        if(map.isEmpty()) return true;
        return false;
    }
}
