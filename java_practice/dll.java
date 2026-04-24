package java_practice;
class Node{
    int data;
    Node prev;
    Node next;

    public Node(int data,Node prev,Node next){
        this.data=data;
        this.prev=prev;
        this.next=next;

    }
}
public class dll {
    Node st=null;

    public dll(Node st){
        this.st=st;
    }

    public boolean isempty(){
        return st==null;
    }

    public void insert_front(int data){
        Node n=new Node(data,null,st);
        if(this.isempty()){
            st=n;
        }
        else{
        st.prev=n;
        st=n;
        }
    }

    public void insert_last(int data){
        Node n=new Node(data,null,null);
        if(this.isempty()==true){
            st=n;
        }
        else{
        Node temp=st;
        while(temp.next!=null){
            temp=temp.next;
        }
        temp.next=n;
        n.prev=temp;
    }
    }

    public int delete_front(){
        if(this.isempty()){
            System.out.println("list is empty");
            return -1;
        }
        int data=st.data;
        if(st.next==null){
            st=null;
        }
        else{
        Node temp=st;
        st=st.next;
        st.prev.next=null;
        st.prev=null;
        }
        return data;
    }

    public int delete_last(){
        if(this.isempty()){
            System.out.println("list is empty");
            return -1;
        }
        if(st.next==null){
            st=null;
            return -1;
        }else{
        Node temp=st;
        while(temp.next!=null){
            temp=temp.next;
        }
        temp.prev.next=null;
        temp.prev=null;

        return temp.data;}
    }

    public void display(){
        if(this.isempty()){
            System.out.println("list is empty");
        }
        else{
        Node temp=st;
        while(temp!=null){
            System.out.print(temp.data+" ");
            temp=temp.next;
        }
        }
    }

    public Node search(int data){
        if(this.isempty()){
            System.out.println("list is empty");
            return null;
        }
        Node temp=st;
        while(temp!=null){
            if(temp.data==data){
                System.out.println("found data");
                return temp;
            }
            temp=temp.next;
        }
        System.out.println("not found");
        return null;
    }
    public static void main(String[] args) {
        dll d=new dll(null);
        // d.display();
        d.insert_front(2);
        d.insert_front(3);
        d.insert_front(4);
        d.insert_last(1);
        
        d.insert_last(0);
        System.out.println(d.delete_front());
        System.out.println(d.delete_last());
        d.display();
        d.search(4);
    }
}
