import { useEffect, useState } from "react";

import { useParams } from "react-router-dom";


import DashboardLayout from "../../layouts/DashboardLayout";

import ChartCard from "../../components/ChartCard";


import {

    getCompanyById

} from "../../services/adminService";







function CompanyDetails(){



const {id}=useParams();


const [company,setCompany]=useState(null);

const [loading,setLoading]=useState(true);

const [error,setError]=useState("");








useEffect(()=>{


loadCompany();


},[]);









const loadCompany = async()=>{


try{


const data = await getCompanyById(id);


setCompany(data);



}

catch(err){


console.log(err);


setError(
"Unable to load company details"
);


}

finally{


setLoading(false);


}


};









if(loading){


return(

<DashboardLayout>

<h2>

Loading company details...

</h2>

</DashboardLayout>


);


}









return(


<DashboardLayout>





<h1>

{company?.company_name}

</h1>



<p>

Company Profile

</p>









{
error &&

<p className="error">

{error}

</p>

}









<ChartCard title="Company Information">



<p>

<b>
Company Name:
</b>

{" "}

{company?.company_name || "-"}

</p>





<p>

<b>
Sector:
</b>

{" "}

{company?.sector || "-"}

</p>





<p>

<b>
Industry:
</b>

{" "}

{company?.industry || "-"}

</p>





<p>

<b>
CIN:
</b>

{" "}

{company?.cin || "-"}

</p>





<p>

<b>
Status:
</b>

{" "}

{company?.status || "-"}

</p>





</ChartCard>









<ChartCard title="Document Status">



<table className="data-table">


<thead>

<tr>

<th>
Document
</th>

<th>
Status
</th>

</tr>

</thead>





<tbody>


<tr>

<td>
BRSR Report
</td>


<td>
Pending Verification
</td>


</tr>





<tr>

<td>
Financial Statements
</td>


<td>
Pending Verification
</td>


</tr>



</tbody>


</table>





</ChartCard>









<ChartCard title="ESGFIN Assessment Status">



<div className="kpi-grid">



<div className="kpi-card">

<h3>
ESG Score
</h3>

<h2>
--
</h2>

</div>





<div className="kpi-card">

<h3>
Financial Score
</h3>

<h2>
--
</h2>

</div>





<div className="kpi-card">

<h3>
Integrated ESGFIN Score
</h3>

<h2>
--
</h2>

</div>





</div>





</ChartCard>









</DashboardLayout>


);


}



export default CompanyDetails;