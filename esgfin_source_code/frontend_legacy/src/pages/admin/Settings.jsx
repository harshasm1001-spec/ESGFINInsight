import { useEffect, useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";


import ChartCard from "../../components/ChartCard";


import {

getCurrentUser

} from "../../services/authService";







function Settings(){



const [user,setUser]=useState(null);

const [apiStatus,setApiStatus]=useState("Checking...");









useEffect(()=>{


loadSettings();


},[]);









const loadSettings = async()=>{


try{


const userData = await getCurrentUser();


setUser(userData);



setApiStatus(

"Connected"

);



}

catch(error){


console.log(error);



setApiStatus(

"Connection Failed"

);


}



};









return(


<DashboardLayout>





<h1>

Admin Settings

</h1>



<p>

Manage platform information and system status

</p>









<ChartCard title="User Information">





<table className="data-table">


<tbody>



<tr>


<td>

Name

</td>


<td>

{

user?.full_name ||

"-"

}

</td>


</tr>





<tr>


<td>

Email

</td>


<td>

{

user?.email ||

"-"

}

</td>


</tr>





<tr>


<td>

Role

</td>


<td>

{

user?.role ||

"Admin"

}

</td>


</tr>





</tbody>


</table>







</ChartCard>









<ChartCard title="System Status">





<table className="data-table">


<tbody>



<tr>


<td>

Backend API

</td>


<td>

🟢 {apiStatus}

</td>


</tr>





<tr>


<td>

Platform

</td>


<td>

ESGFIN Insight

</td>


</tr>





<tr>


<td>

Version

</td>


<td>

1.0.0

</td>


</tr>





<tr>


<td>

Assessment Engine

</td>


<td>

Active

</td>


</tr>





</tbody>


</table>







</ChartCard>









<ChartCard title="Platform Modules">





<ul>


<li>

🌱 ESG Readiness Engine

</li>


<li>

💰 Financial Compliance Engine

</li>


<li>

⭐ Integrated ESGFIN Engine

</li>


<li>

🤖 AI Gap Analysis & Recommendations

</li>


<li>

📊 Ranking & Benchmarking

</li>



</ul>







</ChartCard>









</DashboardLayout>


);


}



export default Settings;