import { useEffect,useState } from "react"
import { Link, useNavigate } from "react-router-dom"

const Home  = ()=>{
    const [token, setToken] = useState(localStorage.getItem('token'));
    const [user, setinfo] = useState({});
    const navigate = useNavigate()

    useEffect(() => {
        const fetchUser = async () => {
            const userid = localStorage.getItem('userId');
            const response = await fetch(`http://127.0.0.1:5000/api/user`, {
                method: "POST",
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ token, userid })
            });
            const data = await response.json();
            setinfo(data);
        };
        fetchUser();
    }, [token])

    return (<>
    {
        token ?
        <div>
            <h1>hello {user.name}</h1>
            <div><input type="text" /> <button disabled={true}>create</button></div>
            <table>
                <tr>
                    <th>
                        title
                    </th>
                    <th>
                        content
                    </th>
                    <th>
                        actions
                    </th>
                </tr>
                {user.posts && user.posts.map((pst) => (
                    <tr key={pst.id}>
                        <td>{pst.title}</td>
                        <td>{pst.content}</td>
                        <td>
                            <button disabled={true}>edit</button>
                            <button disabled={true}>delete</button>
                        </td>
                    </tr>
                ))}
            </table>
        </div>:
        <div>
            <h1>Home</h1>

            <p><Link to="/login">Login</Link></p>
            <p><Link to="/register">Register</Link></p>
        </div>
    }


    
    </>)
}

export default Home