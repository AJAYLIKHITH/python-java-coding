package java_practice;

class node{
    int data;
    node next;
    public node(int data,node next){
        this.data=data;
        this.next=next;
    }
}
public class linkedlist {
    node st;
    public void linkedlist(node st){
        this.st=st;
    }

    public boolean isempty(){
        if (st==null){
            return true;
        }
        else{
            return false;
        }
    }

    public void  insertfirst(int data){
        node n=new node(data,this.st);
        this.st=n;
    }

    public void insertlast(int data){
        node n=new node(data,null);
        if(this.isempty()){
            this.st=n;
        }
        else{
            node temp=this.st;
            while(temp.next!=null){
                temp=temp.next;
            }
            temp.next=n;
        }
    }

    public int deletefirst(){
        if(this.isempty()){
            System.out.println("list is empty");
            return -1;
        }
        else{
            node temp=this.st;
            this.st=this.st.next;
            temp.next=null;
            return temp.data;
        }
    }

    public int deletelast(){
        if(this.isempty()){
            System.out.println("list is empty");
            return -1;
        }
        if(st.next==null){
            int data=this.st.data;
            this.st=null;
            return data;
        }   
        else{
            node temp=this.st;
            while(temp.next.next!=null){
                temp=temp.next;
            }
            int data=temp.next.data;
            temp.next=null;
            return data;
        }
    }
    public void display(){
        if (this.isempty()){
            System.out.println("list is empty");
        }
        else{
            node temp=this.st;
            while(temp!=null){
                System.out.print(temp.data+" ");
                temp=temp.next;
            }
        }
    }

    public node search(int key){
        node temp=this.st;
        while(temp!=null){
            if(temp.data==key){
                System.out.println("found");
                return temp;
            }
            temp=temp.next;
        }
        System.out.println("not found");
        return null;
    }

    public void insertafter(int data,int key){
        node n=new node(data,null);
        node temp=this.search(key);
        if(temp==null){
            System.out.println("cannot insert");
        }
        else{
            n.next=temp.next;
            temp.next=n;

        }
    }
    public static void main(String[] args) {
        linkedlist l1=new linkedlist();
        l1.insertfirst(1);
        // l1.display();
        l1.insertfirst(3);
        l1.insertfirst(4);
        l1.insertfirst(5);
        // l1.display();
        l1.insertlast(2);
        l1.insertlast(7);
        // l1.display();
        System.out.println("deleted element is "+l1.deletefirst());
        l1.display();
        System.out.println("deleted element is"+l1.deletelast());
        l1.display();

        l1.search(3);
        l1.insertafter(9, 3);
        l1.display();
    }
}

