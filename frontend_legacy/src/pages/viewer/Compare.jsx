import { useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";

import ChartCard from "../../components/ChartCard";


import {

compareCompanies

} from "../../services/viewerService";






function Compare(){



const [companyIds,setCompanyIds]=useState("");

const [comparison,setComparison]=useState(null);

const [message,setMessage]=useState("");

const [loading,setLoading]=useState(false);









const loadComparison = async()=>{


if(!companyIds){


setMessage(

"Enter company IDs"

);


return;


}




try{


setLoading(true);




const ids = companyIds

.split(",")

.map(

id=>Number(id.trim())

);






const data = await compareCompanies(

ids

);





setComparison(data);



}

catch(error){


console.log(error);



setMessage(

"Unable to compare companies"

);


}



finally{


setLoading(false);


}



};









return(


<DashboardLayout>





<h1>

Company Comparison

</h1>



<p>

Compare ESG, Financial and Integrated ESGFIN performance

</p>









<ChartCard title="Select Companies">





<div className="form-group">


<label>

Company IDs

</label>



<input


type="text"


placeholder="Example: 1,2,3"


value={companyIds}


onChange={(e)=>

setCompanyIds(e.target.value)

}


/>


</div>







<button

className="primary-btn"

onClick={loadComparison}

>

{

loading

?

"Comparing..."

:

"Compare"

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

comparison &&


<ChartCard title="Comparison Result">





<table className="data-table">


<thead>


<tr>

<th>

Company

</th>


<th>

ESG Score

</th>


<th>

Financial Score

</th>


<th>

Integrated Score

</th>


<th>

Category

</th>


</tr>


</thead>







<tbody>


{

comparison.map

?

comparison.map(

(company,index)=>(


<tr key={index}>


<td>

{

company.company_name ||

company.name

}

</td>



<td>

{

company.esg_score ||

0

}

</td>



<td>

{

company.financial_score ||

0

}

</td>



<td>

{

company.integrated_score ||

company.score ||

0

}

</td>



<td>

{

company.category ||

""

}

</td>



</tr>


)


)

:

null


}



</tbody>


</table>







</ChartCard>


}








</DashboardLayout>


);


}



export default Compare;