import React, { useEffect, useState } from "react";
import { NavigationContainer } from "@react-navigation/native";
import AppNavigator from "./src/navigation/AppNavigator";
import { getToken } from "./src/storage/tokenStorage";
import Loader from "./src/components/Loader";

const App = () => {
  const [token, setToken] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const bootstrap = async () => {
      const stored = await getToken();
      setToken(stored);
      setLoading(false);
    };
    bootstrap();
  }, []);

  if (loading) {
    return <Loader />;
  }

  return (
    <NavigationContainer>
      <AppNavigator token={token} setToken={setToken} />
    </NavigationContainer>
  );
};

export default App;
