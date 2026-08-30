import { NavLink } from "react-router-dom";

import { useAuth } from "../context/AuthContext";

import "../styles/sidebar.css";





function Sidebar(){


const {user,logout}=useAuth();



const role = user?.role || "Admin";







const adminMenu=[


{
name:"Dashboard",
path:"/admin",
icon:"🏠"
},


{
name:"Companies",
path:"/admin/companies",
icon:"🏢"
},


{
name:"Documents",
path:"/admin/documents",
icon:"📄"
},


{
name:"Upload Documents",
path:"/admin/documents/upload",
icon:"⬆️"
},


{
name:"Processing Queue",
path:"/admin/processing",
icon:"⚙️"
},


{
name:"ESG Assessment",
path:"/admin/esg",
icon:"🌱"
},


{
name:"Financial Assessment",
path:"/admin/financial",
icon:"💰"
},


{
name:"Integrated Score",
path:"/admin/integrated",
icon:"⭐"
},


{
name:"Reports",
path:"/admin/reports",
icon:"📊"
},


{
name:"Settings",
path:"/admin/settings",
icon:"⚙️"
}


];









const analystMenu=[


{
name:"Dashboard",
path:"/analyst",
icon:"🏠"
},


{
name:"ESG Review",
path:"/analyst/esg",
icon:"🌱"
},


{
name:"Financial Review",
path:"/analyst/financial",
icon:"💰"
},


{
name:"Integrated Review",
path:"/analyst/integrated",
icon:"⭐"
},


{
name:"Reports",
path:"/analyst/reports",
icon:"📊"
}


];









const companyMenu=[


{
name:"Dashboard",
path:"/company",
icon:"🏠"
},


{
name:"My Scores",
path:"/company/scores",
icon:"📈"
},


{
name:"Change Requests",
path:"/company/requests",
icon:"📝"
},


{
name:"AI Recommendations",
path:"/company/recommendations",
icon:"🤖"
},


{
name:"Reports",
path:"/company/reports",
icon:"📄"
}


];









const viewerMenu=[


{
name:"Dashboard",
path:"/viewer",
icon:"🏠"
},


{
name:"Ranking",
path:"/viewer/ranking",
icon:"🏆"
},


{
name:"Compare Companies",
path:"/viewer/compare",
icon:"📊"
},


{
name:"Reports",
path:"/viewer/reports",
icon:"📄"
}


];









let menu=[];



switch(role){


case "Admin":

menu=adminMenu;

break;



case "Analyst":

menu=analystMenu;

break;



case "Company":

menu=companyMenu;

break;



case "Viewer":

menu=viewerMenu;

break;



default:

menu=[];


}









return(


<div className="sidebar">





<h2>

ESGFIN

<br/>

<span>

Insight

</span>

</h2>









<div className="role-box">


Role


<b>

{role}

</b>


</div>









<nav>


{

menu.map(

(item,index)=>(


<NavLink


key={index}


to={item.path}


className={({isActive})=>

isActive

?

"active"

:

""

}



>


<span style={{marginRight:"10px"}}>

{item.icon}

</span>


{item.name}


</NavLink>


)


)

}


</nav>









<button


className="logout"


onClick={logout}


>

Logout

</button>








</div>


);


}



export default Sidebar;