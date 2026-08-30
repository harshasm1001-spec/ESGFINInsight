import { useEffect, useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";


import ChartCard from "../../components/ChartCard";


import {

getCompanies

} from "../../services/adminService";


import {

getIntegratedReport

} from "../../services/integratedService";







function AnalystReports(){



const [companies,setCompanies]=useState([]);


const [companyId,setCompanyId]=useState("");


const [report,setReport]=useState(null);


const [message,setMessage]=useState("");

const [loading,setLoading]=useState(false);









useEffect(()=>{


loadCompanies();


},[]);









const loadCompanies = async()=>{


try{


const data = await getCompanies();


setCompanies(data || []);



}

catch(error){


console.log(error);


}



};









const loadReport = async()=>{


if(!companyId){


setMessage(

"Select company first"

);


return;


}




try{


setLoading(true);



const data = await getIntegratedReport(

companyId

);



setReport(data);



}

catch(error){


console.log(error);


setMessage(

"Unable to load report"

);


}

finally{


setLoading(false);


}



};









return(


<DashboardLayout>





<h1>

Analyst Reports

</h1>



<p>

Review generated ESGFIN assessment reports

</p>









<ChartCard title="Select Company">





<select


value={companyId}


onChange={(e)=>

setCompanyId(e.target.value)

}


>


<option value="">

Select Company

</option>





{

companies.map(

(company)=>(


<option

key={company.id}

value={company.id}

>


{company.company_name}


</option>


)


)

}



</select>








<button


className="primary-btn"


onClick={loadReport}


disabled={loading}


>


{

loading

?

"Loading..."

:

"View Report"

}



</button>







{

message &&

<p>

{message}

</p>

}



</ChartCard>









{

report &&


<ChartCard title="Integrated ESGFIN Report">





<table className="data-table">


<thead>


<tr>


<th>

Parameter

</th>


<th>

Details

</th>


</tr>


</thead>





<tbody>


<tr>


<td>

ESG Score

</td>


<td>

{

report.esg_score ||

0

}

</td>


</tr>





<tr>


<td>

Financial Score

</td>


<td>

{

report.financial_score ||

0

}

</td>


</tr>





<tr>


<td>

Integrated Score

</td>


<td>

{

report.integrated_score ||

report.score ||

0

}

</td>


</tr>





<tr>


<td>

Category

</td>


<td>

{

report.category ||

"Pending"

}

</td>


</tr>





</tbody>


</table>







</ChartCard>


}









</DashboardLayout>


);


}



export default AnalystReports;